"""Tables never scroll sideways (teacher 2026-11-08: "en halua että taulukkoja täytyy scrollata").

The cells of a table wrap their words at every width (site.css). A long Finnish word in a header ("satunnaisvirhe",
"vaihteluvälin") does not break by itself, because browsers hyphenate Finnish unevenly (Chromium has no Finnish
dictionary), so the build puts soft hyphens (U+00AD, shown only at a line break) at the syllable boundaries of every
long word in a table cell of a Finnish page (and at the joint of a compound whose later part begins with a vowel,
hyphenate_card: "Läm-pö-ener-gia", never "Lämpöe-nergia", work queue 8i-b); a heading written as one formula of words ($\\text{...}$) gets its
words out of the formula, since a formula never wraps. Other formulas ($...$) and tags are left alone. check_layout.py fails a page
whose table is wider than its box.

Usage: python scripts/tablefit.py "satunnaisvirhe"   (prints the word with its breaks marked)"""
import pathlib, re, sys

SHY = "\u00ad"
VOWELS = set("aeiouyäöåAEIOUYÄÖÅ")
MIN_WORD = 9                                       # shorter words fit a phone's narrowest column as they are
CELL = re.compile(r"(<(?:t[hd]|caption)\b[^>]*>)(.*?)(<\\?/(?:t[hd]|caption)>)", re.S)   # <\/td>: a cell inside a script's JSON string (a simulation's table text) ends there, not at the page's next real </td>
SKIP = re.compile(r"(<[^>]*>|\$\$.*?\$\$|\$[^$]*\$|\\\(.*?\\\)|&[#\w]+;)", re.S)   # tags, formulas, entities
WORD = re.compile(r"[A-Za-zÅÄÖåäö]{%d,}" % MIN_WORD)


EN_ONLY = 'class="kr-en"'          # jaksot.page_body wraps a unit's English content (a course taught in English) in <div class="kr-en" lang="en">


def finnish_page(html):
    """Whether Finnish syllable rules may hyphenate this page: its <html> says lang="fi" and it carries no English-only
    unit content. A unit written in English is served unchanged in every site language folder, so the page's own
    language says nothing about its words (71.5: "atmosp-here", "ra-diation" on /transatlantic-lesson-2)."""
    return re.search(r'<html[^>]*\blang="fi\b', html[:400]) is not None and EN_ONLY not in html


def hyphenate_fi(word):
    """Finnish syllable rule: a break before a consonant that is followed by a vowel (sa-tun-nais-vir-he, spekt-ri);
    at least two letters stay on each side."""
    out = []
    for i, ch in enumerate(word):
        if 2 <= i <= len(word) - 2 and ch not in VOWELS and word[i + 1] in VOWELS and word[i - 1].isalpha():
            out.append(SHY)
        out.append(ch)
    return "".join(out)


HOIST = re.compile(r"\$\\text\{([^{}$\\]* [^{}$\\]*)\}(?:\\[ ,;]|\s)*(\([^$]*\))?\$")


def _hoist(m):
    r"""A heading set as one formula of words, "$\text{etäisyys kasvaimesta}\ (\text{cm})$", cannot wrap: its words
    go out of the formula and only the unit stays maths, "etäisyys kasvaimesta $(\text{cm})$"."""
    return m.group(1) + (f" ${m.group(2)}$" if m.group(2) else "")


def _cell(text, finnish):
    text = HOIST.sub(_hoist, text)
    if not finnish: return text
    parts = SKIP.split(text)
    return "".join(p if i % 2 else WORD.sub(lambda m: hyphenate_card(m.group(0)), p) for i, p in enumerate(parts))


def fit(html, finnish):
    """Every table cell and caption of a built page: headings of words out of their formula, and on a Finnish page
    soft hyphens in the long words. Running it again changes nothing."""
    return CELL.sub(lambda m: m.group(1) + _cell(m.group(2).replace(SHY, ""), finnish) + m.group(3), html)


CARD_TITLE = re.compile(r'(<div class="ch-box">(?:(?!</li>).)*?(?:<a href="[^"]*">|<span class="ch-title">))(.*?)(</a>|</span>)', re.S)
CARD_WORD = re.compile(r"[A-Za-zÅÄÖåäö]{14,}")     # a card's title column holds about 14 letters: a shorter word goes whole to the next line


PARTS = re.compile(r"(?<=[a-zåäö]{3})(?=(?:energia|asteikko|aalto|aallo|aika|uuni|ääni|aktiivi|ulottei))")


def _listed_joints():
    f = pathlib.Path(__file__).with_name("hyphen_joints.txt")
    return [(a + b, len(a)) for a, b in (l.strip().split("|") for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#"))]


JOINTS = _listed_joints()


def joints(word):
    """The places (indexes) where a compound's parts meet: PARTS and the listed joints of hyphen_joints.txt."""
    low = word.lower()
    found = {m.start() for m in PARTS.finditer(low)}
    for text, n in JOINTS:
        i = low.find(text)
        while i >= 0:
            found.add(i + n); i = low.find(text, i + 1)
    return sorted(i for i in found if 0 < i < len(word))


def hyphenate_card(word):
    """hyphenate_fi with the joints of compounds: the syllable rule alone breaks a consonant away from its word before a
    vowel-initial part ("potentiaa-lienergia", "pätevyysa-lue") or into a part's first cluster ("Mas-saspektrometri").
    The word is broken at each joint and the parts hyphenated on their own."""
    cuts = [0] + joints(word) + [len(word)]
    return SHY.join(hyphenate_fi(word[a:b]) for a, b in zip(cuts, cuts[1:]))


def cards(html, finnish):
    """The title of every chapter, unit and investigation card (cardgrid.py) on a Finnish page: soft hyphens in its
    very long words, so that "Liukukitkakertoimen" breaks at a syllable with a hyphen and not in the middle of one
    without (UI audit 2026-11-10, finding 16; site.css asks for hyphens:auto, which Chromium has no Finnish
    dictionary for). Running it again changes nothing."""
    if not finnish: return html
    def one(m):
        parts = SKIP.split(m.group(2).replace(SHY, ""))
        return m.group(1) + "".join(p if i % 2 else CARD_WORD.sub(lambda w: hyphenate_card(w.group(0)), p) for i, p in enumerate(parts)) + m.group(3)
    return CARD_TITLE.sub(one, html)


PRACTICE_TITLE = re.compile(r'(<div class="[^"]*\bpractice-task\b[^"]*"[^>]*><h3>)(<span class="ex-num">(?:<span class="visually-hidden">[^<]*</span>)?[^<]*</span>)([^<]*)')


def practice_titles(html, finnish):
    """The title of every Sovella task (`.practice-task > h3`) on a Finnish page: soft hyphens in its very long words,
    so that "Demonstraatiokondensaattori" breaks at a syllable with a hyphen and does not run under the "Avaa isoksi"
    icon at 360 px (fy9-sahkokentta; Chromium has no Finnish dictionary for hyphens:auto). Running it again changes nothing."""
    if not finnish: return html
    return PRACTICE_TITLE.sub(lambda m: m.group(1) + m.group(2) + CARD_WORD.sub(lambda w: hyphenate_card(w.group(0)), m.group(3).replace(SHY, "")), html)


KC_ITEM = re.compile(r'(<div class="kc-item"[^>]*><dt>)(.*?)(</dt><dd>)(.*?)(</dd>)', re.S)


def kc_items(html, finnish):
    """The no-JavaScript concept-card list (concept_cards.static_card) on a Finnish page: soft hyphens in the long words of
    term and definition (work queue 8d). Running it again changes nothing."""
    if not finnish: return html
    def hy(t):
        parts = SKIP.split(t.replace(SHY, ""))
        return "".join(p if i % 2 else WORD.sub(lambda w: hyphenate_card(w.group(0)), p) for i, p in enumerate(parts))
    return KC_ITEM.sub(lambda m: m.group(1) + hy(m.group(2)) + m.group(3) + hy(m.group(4)) + m.group(5), html)


if __name__ == "__main__":
    for w in sys.argv[1:]: print(hyphenate_card(w).replace(SHY, "-"))
