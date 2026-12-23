"""Ahjo Makerspace's blocks (work queue 14): what Ahjo's pages are made of, in the shared block library (scripts/jaksot.py:
lohko, draw). scripts/ahjo.py composes each page as a list of these from jaksot/ahjo/jakso.json and draws none of it."""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jaksot
from ahjo import (BANK, LOGO_SRC, MARK_SRC, PAGE, PAGED, PROJECTS, SAFETY, STARTERS_PUB, art, count, course_icon_svg, course_info,
                  course_page, draw, esc, figure_module, guide_md, icon, item_name, lesson_page, resolve, safety_file, unit_of)


def nav(d, current):
    u = d["ui"]
    items = [(PAGE, u["nav_home"]), (PAGE + "#opintojaksot", u["nav_courses"]), (BANK, u["nav_bank"]), (PROJECTS, u["nav_projects"]),
             (PAGE + "#laitteisto", u["nav_equipment"]), (SAFETY, u["nav_safety"])]
    return jaksot._nav("ahjo-nav", u["nav_label"], items, current)


def hero(d, title, lead, current, big=False, extra="", logo=None):
    """The section's own banner: the original logo (large on the start page), the school's line, the heading. A course
    page passes its own logo (the course icon, large) and shows Ahjo's logo in its shared section (teacher 2026-11-08)."""
    size = 168 if big else 124
    return (f'<header class="ahjo-hero{" ahjo-hero-big" if big else ""}">'
            + (logo or f'<img class="ahjo-logo" src="{LOGO_SRC}" alt="{esc(d["ui"]["logo_alt"])}" width="{size}" height="{size}">') +
            f'<div class="ahjo-hero-text"><p class="ahjo-eyebrow">{esc(d["eyebrow"])}</p><h1>{esc(title)}</h1>'
            f'<p class="ahjo-lead">{esc(lead)}</p>{extra}</div></header>' + nav(d, current))


def chips(codes, names):
    return "".join(f'<span class="ahjo-chip">{esc(names(c)[0])}</span>' for c in codes)


def lesson_links(d, l, ref):
    """A lesson's guides and chapters: an Ahjo guide once it has a page (draft or ready), a chapter or TVT guide once
    published (in Finnish only where the language has none); nothing is linked before its page exists."""
    u = d["ui"]; out = []
    for gid in l.get("guides", []):
        r = next((r for r in d["resources"] if r.get("id") == gid), None)
        if r:
            if r["status"] in PAGED: out.append(f'<a href="{gid}.html">{esc(r["title"])}</a>')
            continue
        got = ref(gid)
        if got: out.append(f'<a href="{gid}.html">{esc(got[0])}</a>' + (f' <span class="ahjo-tag">{esc(u["res_in_finnish"])}</span>' if got[2] else ""))
    return out


def lesson_art(c, i):
    """The lesson's own picture; the course's, should a lesson not have one yet."""
    k = c["code"].lower()
    return art(f"{k}-{i}") or art(k)


def start_button(href, label, cls="ahjo-cta"):
    return f'<a class="{cls}" href="{href}"><span>{esc(label)}</span><span aria-hidden="true"> →</span></a>'


def lesson_cards(d, c, ls):
    """Ahjo 1's lesson cards on the course page (teacher 2026-11-09): the number, the picture, a short title (what is
    made), one sentence of what you get done, and the link; nothing else, so the page reads in seconds."""
    u = d["ui"]; out = []
    for i in ls:
        l = c["lessons"][i - 1]
        out.append(f'<li id="tunti-{i}"><a class="ahjo-lcard" id="kortti-{i}" href="{lesson_page(c["code"], i)}"><span class="ahjo-lcard-art">{lesson_art(c, i)}</span>'
                   f'<span class="ahjo-lcard-b"><span class="ahjo-lcard-n">{esc(u["lesson_n"].replace("{n}", str(i)))}</span>'
                   f'<span class="ahjo-lcard-t">{esc(l.get("make") or l["title"])}</span><span class="ahjo-lcard-x">{esc(l["output"])}</span>'
                   f'<span class="ahjo-lcard-go">{esc(u["lesson_open"].replace("{n}", str(i)))}<span aria-hidden="true"> →</span></span></span></a>'
                   f'<a class="ahjo-lcard-timer" href="{esc(u["lesson_timer_href"])}">{esc(u["lesson_timer"])}</a></li>')   # B 767: one press to a 10 minute timer
    return '<ol class="ahjo-lcards">' + "".join(out) + '</ol>'


def path_section(d, c, k):
    """Ahjo 2's project path (teacher 2026-11-09): the seven stages in order, the lessons under each, the five hand-ins
    marked on their lessons; the whole course at a glance."""
    u = d["ui"]; steps = []
    for n, x in enumerate(c["units"], 1):
        rows = "".join(f'<li id="tunti-{i}"><a id="kortti-{i}" href="{lesson_page(c["code"], i)}"><span class="ahjo-path-n">{i}</span>'
                       f'<span class="ahjo-path-t">{esc(c["lessons"][i - 1]["title"])}'
                       + (f'<span class="ahjo-path-m">{icon("notebook", "ahjo-icon ahjo-path-mi")}{esc(c["lessons"][i - 1]["milestone"])}</span>' if c["lessons"][i - 1].get("milestone") else "")
                       + '</span></a></li>' for i in x["lessons"])
        steps.append(f'<li class="ahjo-path-step"><h3><span class="ahjo-path-sn">{n}</span>{esc(x["title"])}</h3><ol class="ahjo-path-ls">{rows}</ol></li>')
    return (f'<section class="ahjo-sec" id="oppitunnit" aria-labelledby="h-{k}-path"><h2 id="h-{k}-path">{esc(u["path_h"])}</h2>'
            f'<p class="ahjo-sec-lead">{esc(u["path_lead"])}</p><ol class="ahjo-path">{"".join(steps)}</ol>'
            + (f'<p class="ahjo-plan-note ahjo-flex"><span class="ahjo-meta-l">{esc(u["flex_h"])}:</span> {esc(c["flex"])}</p>' if c.get("flex") else "")
            + '</section>')


def start_section(u, c, k, lesson=False):
    """Ahjo 2's opening challenge with all its steps: on the course page (where its button leads) and on lesson 1."""
    st = c.get("start")
    if not st: return ""
    sid = "aloitushaaste-tunti" if lesson else "aloitushaaste"
    return (f'<section class="ahjo-sec ahjo-quick ahjo-course-start" id="{sid}" aria-labelledby="h-{k}-{sid}"><h2 id="h-{k}-{sid}">{esc(u["course_start_h"])}: {esc(st["title"])}</h2>'
            f'<p class="ahjo-proj-meta"><span class="ahjo-chip">{esc(u["challenge_min"].replace("{n}", str(st["minutes"])))}</span>'
            + ("" if lesson else f'<a class="ahjo-chip ahjo-chip-link" href="{lesson_page(c["code"], 1)}">{esc(u["course_start_lesson"])}</a>') + '</p>'
            f'<p>{esc(st["text"])}</p><p class="ahjo-res-meta"><span class="ahjo-meta-l">{esc(u["challenge_materials"])}:</span> {esc(", ".join(st["materials"]))}</p>'
            '<ol class="ahjo-approach ahjo-start-steps">' + "".join(f'<li>{esc(x)}</li>' for x in st["steps"]) + '</ol>'
            f'<p><span class="ahjo-meta-l">{esc(u["course_start_after"])}:</span> {esc(st["after"])}</p></section>')


def about_section(d, c, k):
    """What a student rarely needs first, folded at the end of the course page (teacher 2026-11-09): the goals, the
    licence, how a lesson goes, the topics and the optional deepening. Old links to these anchors open it (ahjo.js)."""
    u = d["ui"]; parts = []
    note = f'<p class="ahjo-plan-note">{esc(u["plan_draft"])}</p>' if c.get("plan_status") == "draft" else ""
    if any(l.get("levels") for l in c["lessons"]) and u.get("approach_structure"):
        parts.append(f'<section id="nain-edetaan" aria-labelledby="h-{k}-approach"><h3 id="h-{k}-approach">{esc(u["approach_structure_h"])}</h3>'
                     '<ol class="ahjo-approach ahjo-structure" type="A">' + "".join(f'<li><span class="ahjo-approach-t">{esc(t)}</span> {esc(x)}</li>' for t, x in u["approach_structure"])
                     + f'</ol><p class="ahjo-plan-note">{esc(u["approach_note"])}</p></section>')
    if c.get("goals"):
        parts.append(f'<section id="tavoitteet" aria-labelledby="h-{k}-goals"><h3 id="h-{k}-goals">{esc(u["course_goals"])}</h3>{note}'
                     f'<p>{esc(u["course_goals_lead"])}</p><ul class="ahjo-goals">' + "".join(f'<li>{esc(g)}</li>' for g in c["goals"]) + '</ul></section>')
    if c.get("assessment"):    # what is assessed (teacher 2026-11-09): the process, not only a working end product
        a = c["assessment"]
        parts.append(f'<section id="arviointi" aria-labelledby="h-{k}-assess"><h3 id="h-{k}-assess">{esc(u["assess_h"])}</h3><p>{esc(a["lead"])}</p>'
                     '<ul class="ahjo-goals">' + "".join(f'<li>{esc(x)}</li>' for x in a["items"]) + f'</ul>' + (jaksot._table_html(a["criteria"], a["criteria"]["caption"]) if a.get("criteria") else "")
                     + f'<p class="ahjo-plan-note">{esc(a["note"])}</p></section>')
    if c.get("license"):
        parts.append(f'<section id="ajokortti" class="ahjo-license" aria-labelledby="h-{k}-license"><h3 id="h-{k}-license">{esc(u["license_h"])}</h3><p>{esc(u["license_text"])}</p>'
                     + ('<ol class="ahjo-license-parts">' + "".join(f'<li><span class="ahjo-approach-t">{esc(t)}.</span> {esc(x)}</li>' for t, x in u.get("license_parts", [])) + '</ol>' if u.get("license_parts") else "")
                     + (f'<h4 class="ahjo-check-h">{esc(u["license_check_h"])}</h4><ul class="ahjo-check">' + "".join(f'<li>{esc(x)}</li>' for x in u["license_check"])
                        + f'</ul><p class="ahjo-plan-note">{esc(u["license_check_note"])}</p>' if u.get("license_check") else "")
                     + (f'<p class="ahjo-plan-note">{esc(u["license_status"])}</p>' if u.get("license_status") else "") + '</section>')
    parts.append(f'<section aria-labelledby="h-{k}-contents"><h3 id="h-{k}-contents">{esc(u["course_contents"])}</h3><ul class="ahjo-topics">'
                 + "".join(f'<li>{esc(t)}</li>' for t in c["topics"]) + '</ul></section>')
    if c.get("deepening"):
        parts.append(f'<section id="syventavat" aria-labelledby="h-{k}-deep"><h3 id="h-{k}-deep">{esc(u["deepening_h"])}</h3><p>{esc(u["deepening_lead"])}</p><ul class="ahjo-deep">'
                     + "".join(f'<li><span class="ahjo-lesson-t">{esc(x["title"])}</span> {esc(x["text"])}</li>' for x in c["deepening"]) + '</ul></section>')
    return (f'<details class="ahjo-about" id="opintojaksosta"><summary><span class="ahjo-about-t">{esc(u["course_about"])}</span>'
            f'<span class="ahjo-about-x">{esc(u["course_about_lead"] if c.get("license") else u["course_about_lead_plain"])}</span></summary><div class="ahjo-about-b">{"".join(parts)}</div></details>')


def course_hero(d, c, title, href, label):
    """A course page's banner: the course's own icon, its name and line, one sentence for the student and the one
    button that starts the work (teacher 2026-11-09)."""
    logo = (course_icon_svg(c["code"], tile=False).strip().replace("<svg ", '<svg class="ahjo-logo ahjo-course-logo" aria-hidden="true" focusable="false" ', 1)
            .replace('width="48" height="48"', 'width="168" height="168"', 1))
    return (f'<header class="ahjo-hero ahjo-hero-big ahjo-course-hero">{logo}<div class="ahjo-hero-text"><p class="ahjo-eyebrow ahjo-eyebrow-logo"><a href="{PAGE}">'
            f'<img class="ahjo-logo ahjo-logo-mini" src="{LOGO_SRC}" alt="{esc(d["ui"]["logo_alt"])}" width="40" height="40"></a>{esc(d["eyebrow"])}</p>'
            f'<h1>{esc(title)}<span class="ahjo-h1-sub"> – {esc(c["subtitle"])}</span></h1><p class="ahjo-lead">{esc(c["pitch"])}</p>'
            f'<p class="ahjo-cta-row">{start_button(href, label)}</p></div></header>' + nav(d, PAGE + "#opintojaksot"))


def safety_box(d, l):
    """The safety topics of what this lesson does, linked to the safety page, with their status: still being prepared
    until the school's staff approve them (never shown as approved here)."""
    u = d["ui"]; tops = [s for s in d["safety"] if s["id"] in l.get("safety", [])]
    note = f'<p class="ahjo-lside-own">{esc(l["safety_note"])}</p>' if l.get("safety_note") else ""
    if not tops: return note or f'<p>{esc(u["lesson_safety_none"])}</p>'
    pending = any(s.get("status", "valmisteilla") != "hyvaksytty" for s in tops)
    return (note + '<ul class="ahjo-lside-list">' + "".join(f'<li><a href="{SAFETY}#{s["id"]}">{esc(s["title"])}</a></li>' for s in tops) + '</ul>'
            + (f'<p class="ahjo-lside-note">{esc(u["lesson_safety_note"])}</p>' if pending else ""))


def final_section(c, k):
    """Ahjo 1's mini project (teacher 2026-11-08): it combines techniques already practised, with 3–5 small options built
    on the lessons, continuing earlier work, or the student's own idea once the teacher approves the plan."""
    f = c.get("final")
    if not f: return ""
    return (f'<section class="ahjo-sec" id="miniprojekti" aria-labelledby="h-{k}-final"><h2 id="h-{k}-final">{esc(f["title"])}</h2>'
            f'<p class="ahjo-sec-lead">{esc(f["text"])}</p><ul class="ahjo-approach ahjo-final">'
            + "".join(f'<li><span class="ahjo-approach-t">{esc(t)}.</span> {esc(x)}</li>' for t, x in f["options"])
            + f'</ul><p class="ahjo-plan-note">{esc(f["own"])}</p></section>')


def snacks_section(u, c, k):
    """Ahjo 2's maker snacks (teacher 2026-11-08): optional 10–15 minute experiments for the middle of the project, no hand-ins."""
    sn = c.get("snacks")
    if not sn: return ""
    return (f'<section class="ahjo-sec" id="maker-valipalat" aria-labelledby="h-{k}-snacks"><h2 id="h-{k}-snacks">{esc(sn["title"])}</h2>'
            f'<p class="ahjo-sec-lead">{esc(sn["text"])}</p><ul class="ahjo-approach ahjo-snacks">'
            + "".join(f'<li><span class="ahjo-approach-t">{esc(x["title"])}</span> <span class="ahjo-chip">{esc(u["snack_min"].replace("{n}", str(x["minutes"])))}</span> {esc(x["text"])}</li>' for x in sn["items"])
            + '</ul></section>')


def equipment_section(d):
    u = d["ui"]; st = d["equipment_status"]
    groups = []
    for g in d["equipment"]:
        items = []
        for it in g["items"]:
            own = None if isinstance(it, str) else it.get("status")
            badge = f' <span class="ahjo-badge-s">{esc(u["status_" + own])}</span>' if own and own != st else ""
            items.append(f'<li>{esc(item_name(it))}{badge}</li>')
        groups.append(f'<section class="ahjo-eq" aria-labelledby="h-eq-{g["id"]}"><h3 id="h-eq-{g["id"]}">{icon(g["icon"])}{esc(g["title"])}</h3>'
                      f'<ul>{"".join(items)}</ul></section>')
    return (f'<section class="ahjo-sec" id="laitteisto" aria-labelledby="h-ahjo-eq"><h2 id="h-ahjo-eq">{esc(u["equipment_h_" + st])}</h2>'
            f'<p class="ahjo-sec-lead">{esc(u["equipment_lead_" + st])}</p><div class="ahjo-equip">{"".join(groups)}</div></section>')


def links_section(d, names):
    u = d["ui"]; cat = {c["id"]: c for c in d["categories"]}
    rows = []
    for l in d["links"]:
        label, href, planned = names(l["course"])
        head = f'<a href="{href}">{esc(label)}</a>' if href else f'<span>{esc(label)}</span> <span class="ahjo-tag">{esc(u["links_planned"])}</span>'
        cs = "".join(f'<li><a href="{BANK}#{c}">{esc(cat[c]["title"])}</a></li>' for c in l.get("categories", []))
        rows.append(f'<li><p class="ahjo-link-name">{head}</p><p class="ahjo-link-text">{esc(l["text"])}</p>'
                    + (f'<ul class="ahjo-link-cats">{cs}</ul>' if cs else "") + '</li>')
    return (f'<section class="ahjo-sec" id="yhteydet" aria-labelledby="h-ahjo-links"><h2 id="h-ahjo-links">{esc(u["links_h"])}</h2>'
            f'<p class="ahjo-sec-lead">{esc(u["links_lead"])}</p><ul class="ahjo-links">{"".join(rows)}</ul></section>')


def filter_bar(u, label, key, values):
    """A row of toggle buttons that shows only the cards whose data-<key> matches (templates/ahjo.js). Hidden until the
    script runs, so without it every card simply shows; the count is read out when it changes."""
    btns = f'<button type="button" class="ahjo-fbtn" data-v="" aria-pressed="true">{esc(u["filter_all"])}</button>' + "".join(
        f'<button type="button" class="ahjo-fbtn" data-v="{esc(v)}" aria-pressed="false">{esc(t)}</button>' for v, t in values)
    return (f'<div class="ahjo-filter" data-key="{key}" data-shown="{esc(u["filter_shown"])}" hidden><p class="ahjo-filter-l" id="f-{key}">{esc(label)}</p>'
            f'<div class="ahjo-filter-b" role="group" aria-labelledby="f-{key}">{btns}</div><p class="ahjo-filter-n" aria-live="polite"></p></div>')


def challenges_section(d):
    """Ahjo 1's small challenges (15–45 minutes, teacher 2026-11-08): what you make, the time, the lesson it goes with,
    what you need and the three levels. Arts, music, design and crafts as well as electronics."""
    u = d["ui"]; xs = sorted(d.get("challenges", []), key=lambda x: x["lesson"])
    if not xs: return ""
    lessons = next((c.get("lessons", []) for c in d["courses"] if c["code"] == "AHJO1"), [])
    cards = []
    for x in xs:
        lt = lessons[x["lesson"] - 1]["title"] if len(lessons) >= x["lesson"] else ""
        meta = (f'<span class="ahjo-chip">{esc(u["challenge_min"].replace("{n}", str(x["minutes"])))}</span>'
                f'<a class="ahjo-chip ahjo-chip-link" href="{lesson_page("AHJO1", x["lesson"])}">{esc(u["challenge_lesson"].replace("{n}", str(x["lesson"])))}{": " + esc(lt) if lt else ""}</a>'
                + "".join(f'<span class="ahjo-chip">{esc(sj)}</span>' for sj in x["subjects"])
                + (f'<span class="ahjo-badge planned">{esc(u["challenge_induction"])}</span>' if x.get("induction") else ""))
        levels = "".join(f'<li class="ahjo-level ahjo-level-{n}"><span class="ahjo-level-l">{esc(lab)}</span> <span class="ahjo-level-x">{esc(x["levels"][k])}</span></li>'
                         for n, (k, lab) in enumerate(zip(("try", "modify", "challenge"), u["lesson_levels"]), 1))
        cards.append(f'<article class="ahjo-proj ahjo-chal" id="{x["id"]}" aria-labelledby="h-chal-{x["id"]}" data-time="{"short" if x["minutes"] <= 20 else "long"}">'
                     f'<div class="ahjo-proj-head"><h3 id="h-chal-{x["id"]}">{esc(x["title"])}</h3></div>'
                     f'<p class="ahjo-proj-sum">{esc(x["make"])}</p><p class="ahjo-proj-meta">{meta}</p>'
                     + (f'<p class="ahjo-chal-guide"><a href="{x["guide"]}.html">{esc(u["challenge_guide"])} →</a></p>' if x.get("guide") else "")
                     + f'<details class="ahjo-open"><summary>{esc(u["chal_more"])}</summary>'
                     f'<p class="ahjo-res-meta"><span class="ahjo-meta-l">{esc(u["challenge_materials"])}:</span> {esc(", ".join(x["materials"]))}</p>'
                     f'<ul class="ahjo-levels ahjo-chal-levels">{levels}</ul></details></article>')
    return (f'<section class="ahjo-sec" id="pienet-haasteet" aria-labelledby="h-challenges"><h2 id="h-challenges">{esc(u["challenges_h"])}'
            f' <span class="ahjo-count">{len(xs)}</span></h2><p class="ahjo-sec-lead">{esc(u["challenges_lead"])}</p>'
            + filter_bar(u, u["filter_time"], "time", (("short", u["filter_short"]), ("long", u["filter_long"])))
            + f'<div class="ahjo-chal-grid ahjo-filtered">{"".join(cards)}</div></section>')


def project_card(u, p, names):
    """One project card: what it is, the problem, what you learn and need, how success is measured, where it can go,
    and the page that inspired it (a link out of Ruukkilabra, marked as such; the card's text is our own)."""
    ok = p["status"] == "hyvaksytty"
    meta = (f'<span class="ahjo-chip">{esc(u["proj_levels"][p["level"] - 1])}</span>'
            f'<span class="ahjo-chip">{esc(count(u, "proj_lessons", p["lessons"]))}</span>' + chips(p["courses"], names))
    src = "; ".join(f'<a href="{esc(i["url"])}" rel="external noopener">{esc(i["title"])}</a> ({esc(i["source"])})' for i in p.get("inspiration", []))
    rows = [(u["proj_problem"], esc(p["problem"])), (u["proj_skills"], esc(", ".join(p["skills"]))), (u["proj_materials"], esc(", ".join(p["materials"]))),
            (u["proj_success"], esc(p["success"])), (u["proj_next"], esc(p["next"]))]
    if p.get("steps"): rows.insert(3, (u["proj_steps"], "<ol>" + "".join(f"<li>{esc(x)}</li>" for x in p["steps"]) + "</ol>"))   # a drone project's card (teacher 2026-11-12): its steps, its safety limits, what it needs
    if p.get("safety"): rows.append((u["proj_safety"], esc(p["safety"])))
    if p.get("need"): rows.append((u["proj_need"], esc(u["lesson_status"][p["need"]])))
    if p.get("subjects"): rows.append((u["proj_subjects"], esc(", ".join(p["subjects"]))))
    if src: rows.append((u["proj_inspiration"], f'{src} <span class="ahjo-ext">{esc(u["proj_external"])}</span>'))
    return (f'<article class="ahjo-proj{" approved" if ok else ""}" id="{p["id"]}" aria-labelledby="h-proj-{p["id"]}" data-level="{p["level"]}">'
            f'<div class="ahjo-pcard-art">{art(p["art"])}</div>'
            f'<div class="ahjo-proj-head"><h3 id="h-proj-{p["id"]}">{esc(p["title"])}</h3>'
            f'<p class="ahjo-badge{"" if ok else " planned"}">{esc(u["proj_status_" + p["status"]])}</p></div>'
            f'<p class="ahjo-proj-sum">{esc(p["summary"])}</p><p class="ahjo-proj-meta">{meta}</p>'
            f'<details class="ahjo-open"><summary>{esc(u["proj_more"])}</summary>'
            f'<dl class="ahjo-proj-dl">' + "".join(f'<dt>{esc(k)}</dt><dd>{v}</dd>' for k, v in rows) + '</dl></details></article>')


def projects_teaser(d):
    """The start page's pointer to the project bank, with how many topics it has."""
    u = d["ui"]; ps = d.get("projects", [])
    if not ps: return ""
    return (f'<section class="ahjo-sec" id="projektit" aria-labelledby="h-ahjo-projects"><h2 id="h-ahjo-projects">{esc(u["projects_h"])}'
            f' <span class="ahjo-count">{esc(count(u, "projects_count", len(ps)))}</span></h2><p class="ahjo-sec-lead">{esc(u["projects_teaser"])}</p>'
            f'<p class="ahjo-more"><a href="{PROJECTS}">{esc(u["projects_all"])}<span aria-hidden="true"> →</span></a></p></section>')


# --- the blocks ------------------------------------------------------------------------------------------------------
lohko = jaksot.lohko


@lohko("ahjo-banneri")
def _hero(b):
    opening = f'<p class="ahjo-opening">{esc(b["opening"])}</p>' if b.get("opening") else ""
    return hero(b["d"], b["title"], b["lead"], b["current"], b.get("big", False), opening)


@lohko("ahjo-opintojaksot")
def _course_cards(b):
    d, planned, local = b["d"], b["planned"], b["local"]; u = d["ui"]
    # Ahjo 1 and Ahjo 2: name and line from the course registry, topics from ahjo.json
    cards = []
    for c in d["courses"]:
        title, text, _ = course_info(c["code"], planned, local)
        href = course_page(c["code"])
        badges = (f'<p class="ahjo-badge planned">{esc(u["course_status_planned"])}</p>'
                  + (f'<p class="ahjo-badge ahjo-license-badge">{esc(u["license_badge"])}</p>' if c.get("license") else ""))
        cards.append(f'<article class="ahjo-course" id="{c["code"].lower()}" aria-labelledby="h-{c["code"].lower()}">'
                     f'<div class="ahjo-course-art">{art(c["code"].lower())}</div><div class="ahjo-course-head"><h3 id="h-{c["code"].lower()}"><span class="ahjo-course-name"><img class="ahjo-course-icon" src="module-icons/{c["code"].lower()}.svg" alt="" width="40" height="40" aria-hidden="true"><a href="{href}">{esc(title)}</a></span>'
                     f'<span class="ahjo-course-sub">{esc(c["subtitle"])}</span></h3><div class="ahjo-badges">{badges}</div></div>'
                     f'<p class="ahjo-course-text">{esc(text)}</p>'
                     f'<h4 class="visually-hidden">{esc(u["course_contents"])}</h4>'
                     f'<ul class="ahjo-topics">' + "".join(f'<li>{esc(t)}</li>' for t in c["topics"]) + '</ul>'
                     f'<p class="ahjo-more"><a href="{href}">{esc(u["course_page_open"])}<span class="visually-hidden">: {esc(title)}</span><span aria-hidden="true"> →</span></a></p></article>')
    return (f'<section class="ahjo-sec" id="opintojaksot" aria-labelledby="h-ahjo-courses"><h2 id="h-ahjo-courses">{esc(u["courses_h"])}</h2>'
            f'<p class="ahjo-sec-lead">{esc(u["courses_lead"])}</p><div class="ahjo-courses">{"".join(cards)}</div></section>')


@lohko("ahjo-pankin-aiheet")
def _bank_topics(b):
    """The bank's topics with what is ready and what is coming."""
    d = b["d"]; u = d["ui"]; res = resolve(d, b["ref"])
    cats = []
    for c in d["categories"]:
        mine = [e for cat, e in res if cat == c["id"]]
        ready, draft = sum(e["ready"] for e in mine), sum(bool(e.get("draft")) for e in mine)
        coming = len(mine) - ready - draft
        n = " · ".join(([count(u, "bank_ready", ready)] if ready else []) + ([count(u, "bank_draft", draft)] if draft else [])
                       + ([count(u, "bank_coming", coming)] if coming else [])) or u["bank_none"]
        cats.append(f'<li><a href="{BANK}#{c["id"]}">{icon(c["icon"])}<span class="ahjo-cat-t">{esc(c["title"])}</span>'
                    f'<span class="ahjo-cat-n">{esc(n)}</span></a></li>')
    return (f'<section class="ahjo-sec" id="materiaalipankki" aria-labelledby="h-ahjo-bank"><h2 id="h-ahjo-bank">{esc(u["bank_h"])}</h2>'
            f'<p class="ahjo-sec-lead">{esc(u["bank_lead"])}</p><ul class="ahjo-cats">{"".join(cats)}</ul>'
            f'<p class="ahjo-more"><a href="{BANK}">{esc(u["bank_all"])}<span aria-hidden="true"> →</span></a></p></section>')


@lohko("ahjo-projektinosto")
def _projects_teaser(b): return projects_teaser(b["d"])


@lohko("ahjo-laitteisto")
def _equipment(b): return equipment_section(b["d"])


@lohko("ahjo-turvanosto")
def _safety_teaser(b):
    u = b["d"]["ui"]
    return (f'<section class="ahjo-sec ahjo-safety-teaser" id="turvallisuus" aria-labelledby="h-ahjo-safety">{icon("shield", "ahjo-icon ahjo-icon-big")}'
            f'<div><h2 id="h-ahjo-safety">{esc(u["safety_h"])}</h2><p>{esc(u["safety_lead"])}</p><p class="ahjo-draft-short">{esc(u["safety_draft_note"].split(". ")[0])}.</p>'
            f'<p class="ahjo-more"><a href="{SAFETY}">{esc(u["safety_open"])}<span aria-hidden="true"> →</span></a></p></div></section>')


@lohko("ahjo-yhteydet")
def _links(b): return links_section(b["d"], b["names"])


@lohko("ahjo-hyppyrivi")
def _jump(b):
    d = b["d"]; u = d["ui"]
    return (f'<nav class="ahjo-jump" aria-labelledby="h-bank-jump"><p class="ahjo-filter-l" id="h-bank-jump">{esc(u["bank_jump"])}</p><ul>'
            + (f'<li><a href="#pienet-haasteet">{esc(u["challenges_h"])}</a></li>' if d.get("challenges") else "")
            + "".join(f'<li><a href="#{c["id"]}">{esc(c["title"])}</a></li>' for c in d["categories"]) + '</ul></nav>')


@lohko("ahjo-haasteet")
def _challenges(b): return challenges_section(b["d"])


@lohko("ahjo-aineistoluokat")
def _bank_categories(b):
    d, names = b["d"], b["names"]; u = d["ui"]
    res = resolve(d, b["ref"]); secs = []
    for c in d["categories"]:
        mine = sorted((e for cat, e in res if cat == c["id"]), key=lambda e: (not e["ready"], not e.get("draft")))
        items = []
        for e in mine:
            title = (f'<a href="{e["href"]}">{esc(e["title"])}</a>' if e["href"] else f'<span>{esc(e["title"])}</span>')
            lang_tag = f' <span class="ahjo-tag">{esc(u["res_in_finnish"])}</span>' if e["fi_only"] else ""
            badge = e.get("badge") or (None if e["ready"] else u["res_coming"])
            meta = []
            if e["courses"]: meta.append(f'<span class="ahjo-meta-l">{esc(u["res_used_by"])}:</span> {chips(e["courses"], names)}')
            if e["subjects"]: meta.append(f'<span class="ahjo-meta-l">{esc(u["res_subjects"])}:</span> {esc(", ".join(e["subjects"]))}')
            items.append(f'<li class="ahjo-res{"" if e["ready"] or e.get("draft") else " coming"}"><p class="ahjo-res-head"><span class="ahjo-res-title">{title}</span>{lang_tag}'
                         f' <span class="ahjo-kind">{esc(e["kind"])}</span>' + (f' <span class="ahjo-badge planned">{esc(badge)}</span>' if badge else "") + '</p>'
                         f'<p class="ahjo-res-text">{esc(e["text"])}</p>' + "".join(f'<p class="ahjo-res-meta">{m}</p>' for m in meta) + '</li>')
        body = f'<ul class="ahjo-res-list">{"".join(items)}</ul>' if items else f'<p class="ahjo-empty">{esc(u["bank_none"])}</p>'
        secs.append(f'<section class="ahjo-sec ahjo-cat" id="{c["id"]}" aria-labelledby="h-cat-{c["id"]}">'
                    f'<div class="ahjo-cat-top"><div><h2 id="h-cat-{c["id"]}">{icon(c["icon"])}{esc(c["title"])}</h2><p class="ahjo-sec-lead">{esc(c["text"])}</p></div>'
                    f'<div class="ahjo-cat-art">{art(c["id"])}</div></div>{body}</section>')
    return "".join(secs)


# --- a course page ---------------------------------------------------------------------------------------------------
@lohko("ahjo-kurssibanneri")
def _course_hero(b): return course_hero(b["d"], b["c"], b["title"], b["href"], b["label"])


@lohko("ahjo-projektipolku")
def _path(b): return path_section(b["d"], b["c"], b["c"]["code"].lower())


@lohko("ahjo-aloitushaaste")
def _start_challenge(b): return start_section(b["d"]["ui"], b["c"], b["c"]["code"].lower(), lesson=b.get("lesson", False))


@lohko("ahjo-valipalat")
def _snacks(b): return snacks_section(b["d"]["ui"], b["c"], b["c"]["code"].lower())


@lohko("ahjo-kokonaisuudet")
def _units(b):
    d, c = b["d"], b["c"]; u = d["ui"]; k = c["code"].lower()
    out = f'<h2 class="visually-hidden" id="h-{k}-lessons">{esc(u["units_h"])}</h2><div class="ahjo-units" id="oppitunnit">'
    for n, x in enumerate(c["units"], 1):
        a, z = x["lessons"][0], x["lessons"][-1]
        rng = u["unit_lessons"].replace("{a}", str(a)).replace("{b}", str(z)) if a != z else u["unit_lesson"].replace("{a}", str(a))
        out += (f'<section class="ahjo-unit" id="kokonaisuus-{n}" aria-labelledby="h-{k}-unit-{n}"><h3 class="ahjo-unit-h" id="h-{k}-unit-{n}">'
                f'<span class="ahjo-unit-n">{n}</span><span class="ahjo-unit-t">{esc(x["title"])}</span><span class="ahjo-unit-r">{esc(rng)}</span></h3>'
                + lesson_cards(d, c, x["lessons"]) + '</section>')
    return out + '</div>'


@lohko("ahjo-opintojaksosta")
def _about(b): return about_section(b["d"], b["c"], b["c"]["code"].lower())


# --- a lesson page ---------------------------------------------------------------------------------------------------
@lohko("ahjo-tunti-ylapalkki")
def _lesson_top(b):
    d, c, i, title = b["d"], b["c"], b["i"], b["title"]; u = d["ui"]; m = len(c["lessons"])
    return (f'<nav class="ahjo-ltop" aria-label="{esc(title)}"><a class="ahjo-ltop-home" href="{PAGE}"><img src="{MARK_SRC}" alt="{esc(d["title"])}" width="36" height="36"></a>'
            f'<a class="ahjo-ltop-back" href="{course_page(c["code"])}#kortti-{i}"><span aria-hidden="true">← </span>{esc(title)}</a>'
            f'<span class="ahjo-ltop-n">{esc(u["lesson_of"].replace("{n}", str(i)).replace("{m}", str(m)))}</span></nav>')


@lohko("ahjo-tunti-otsake")
def _lesson_head(b):
    d, c, i = b["d"], b["c"], b["i"]; u = d["ui"]; l = c["lessons"][i - 1]; unit = unit_of(c, i)[1]; hands = bool(l.get("levels"))
    return (f'<header class="ahjo-lhead"><div class="ahjo-lhead-art">{lesson_art(c, i)}</div><div class="ahjo-lhead-text">'
            f'<p class="ahjo-eyebrow">{esc(u["lesson_n"].replace("{n}", str(i)))} · {esc(unit["title"])}</p>'
            f'<h1>{esc(l.get("make") or l["title"])}</h1>'
            + (f'<p class="ahjo-lhead-sub">{esc(l["title"])}</p>' if l.get("make") else "")
            + (f'<p class="ahjo-lead">{esc(l["text"])}</p>' if hands else f'<p class="ahjo-lead"><span class="ahjo-meta-l">{esc(u["lesson_now"])}:</span> {esc(l["text"])}</p>'
               f'<p class="ahjo-pace">{esc(u["lesson_pace"])}</p>')
            + (f'<p class="ahjo-lgoal"><span class="ahjo-meta-l">{esc(u["lesson_goal"])}:</span> {esc(l["goal"])}</p>' if l.get("goal") else "")
            + (f'<p class="ahjo-lstatus"><span class="ahjo-chip ahjo-lstatus-{l["status"]}">{esc(u["lesson_status"][l["status"]])}</span></p>' if l.get("status") else "")   # what the lesson needs beyond the present equipment (Dronelabra, teacher 2026-11-12)
            + '</div></header>')


@lohko("ahjo-kaksi-palstaa")
def _two_columns(b): return f'<div class="ahjo-lgrid"><div class="ahjo-lmain">{jaksot.draw(b["main"])}</div>{jaksot.draw(b["side"])}</div>'


def guide_links(d, c, i, ref):
    """The links of a lesson's guides and chapters; a link to another Ahjo page carries the lesson to come back to."""
    q = f'?tunti={lesson_page(c["code"], i)[:-5]}'
    return [re.sub(r'href="([a-z0-9-]+)\.html"', lambda mm: f'href="{mm.group(1)}.html{q}"' if mm.group(1).startswith("ahjo-") else mm.group(0), x)
            for x in lesson_links(d, c["lessons"][i - 1], ref)]


def side_guides(d, c, i, ref):
    """The side column's list: the guides, the lesson's small challenges and, in a project course, the diary guide."""
    u = d["ui"]; links = guide_links(d, c, i, ref); q = f'?tunti={lesson_page(c["code"], i)[:-5]}'
    mine = [x for x in d.get("challenges", []) if c["code"] == "AHJO1" and x["lesson"] == i]
    guides = links + [f'<a href="{BANK}#{x["id"]}">{esc(u["lesson_challenge_card"])}: {esc(x["title"])}</a>' for x in mine]
    diary = next((r for r in d["resources"] if r.get("id") == "ahjo-projektipaivakirja" and r.get("status") in PAGED), None)
    if diary and not any("ahjo-projektipaivakirja.html" in g for g in guides) and not c["lessons"][i - 1].get("levels"):
        guides.insert(0, f'<a href="ahjo-projektipaivakirja.html{q}">{esc(u["lesson_diary"])}</a>')
    return guides


@lohko("ahjo-ennuste")
def _predict(b):
    """The student's prediction, above "start now", so that it is made before the first try shows the answer (B 641)."""
    u, l = b["u"], b["l"]
    return f'<p class="ahjo-predict"><span class="ahjo-meta-l">{esc(u["lesson_predict"])}:</span> {esc(l["predict"])}</p>'


@lohko("ahjo-nyt")
def _now(b):
    """Start now (Ahjo 1) or the next concrete task (Ahjo 2), with the button to the first guide."""
    links = guide_links(b["d"], b["c"], b["i"], b["ref"])
    guide_btn = (f'<p class="ahjo-now-go">{links[0].replace("<a ", "<a class=\"ahjo-cta\" ", 1).replace("</a>", "<span aria-hidden=\"true\"> →</span></a>", 1)}</p>'
                 if links and links[0].startswith("<a ") else "")
    return f'<section class="ahjo-now" aria-labelledby="h-now"><h2 id="h-now">{esc(b["title"])}</h2><p class="ahjo-now-x">{esc(b["text"])}</p>{guide_btn}</section>'


@lohko("ahjo-tasot")
def _levels(b):
    u, l = b["u"], b["l"]
    decide = f'<p class="ahjo-own-decide"><span class="ahjo-meta-l">{esc(u["lesson_decide"])}:</span> {esc(l["decide"])}</p>' if l.get("decide") else ""   # the lesson's own decision (B 611)
    return ('<section class="ahjo-lsec" aria-labelledby="h-levels"><h2 id="h-levels" class="visually-hidden">' + esc(" · ".join(u["lesson_levels"])) + '</h2><ol class="ahjo-steps">'
            + "".join(f'<li class="ahjo-step ahjo-step-{n}"><h3><span class="ahjo-step-l">{esc(lab)}</span> <span class="ahjo-level-n">{esc(note)}</span></h3><p>{esc(l["levels"][key])}</p>{decide if n == 1 else ""}</li>'
                      for n, (key, lab, note) in enumerate(zip(("try", "modify", "challenge"), u["lesson_levels"], u["lesson_level_notes"]), 1)) + '</ol></section>')


@lohko("ahjo-valmista")
def _done(b):
    u, l = b["u"], b["l"]
    if l.get("levels"):
        return (f'<section class="ahjo-lsec ahjo-done" aria-labelledby="h-done"><h2 id="h-done">{esc(u["lesson_done"])}</h2>'
                f'<p class="ahjo-done-row"><span class="ahjo-done-l">{esc(u["lesson_done_base"])}:</span> {esc(l["output"])}</p>'
                + (f'<p class="ahjo-done-row ahjo-done-plus"><span class="ahjo-done-l">{esc(u["lesson_done_plus"])}:</span> {esc(l["output_plus"])}</p>' if l.get("output_plus") else "")
                + '</section>')
    return (f'<section class="ahjo-lsec ahjo-done" aria-labelledby="h-done"><h2 id="h-done">{esc(u["lesson_save"])}</h2>'
            f'<p class="ahjo-done-row">{esc(l["output"])}</p>'
            + (f'<p class="ahjo-done-row ahjo-done-plus"><span class="ahjo-done-l">{esc(u["lesson_milestone"])}:</span> {esc(l["milestone"])}</p>'
               f'<p class="ahjo-done-row ahjo-own">{esc(u["lesson_own"])}</p>' if l.get("milestone") else "")
            + '</section>')


@lohko("ahjo-odottaessa")
def _wait(b):   # while a printer or a robot is busy: work on the same goal (teacher 2026-11-09)
    return (f'<section class="ahjo-lsec ahjo-wait" aria-labelledby="h-wait"><h2 id="h-wait">{icon("clock")}{esc(b["u"]["lesson_wait"])}</h2>'
            f'<p>{esc(b["l"]["wait"])}</p></section>')


@lohko("ahjo-paivakirjaan")
def _diary(b):   # what goes into the project diary from this lesson (Dronelabra, teacher 2026-11-12)
    return (f'<section class="ahjo-lsec ahjo-ldiary" aria-labelledby="h-ldiary"><h2 id="h-ldiary">{icon("notebook")}{esc(b["u"]["lesson_diary_h"])}</h2><ul class="ahjo-lside-list">'
            + "".join(f'<li>{esc(x)}</li>' for x in b["l"]["diary"]) + '</ul></section>')


@lohko("ahjo-yhdessa")
def _peer(b):   # a short way of working together (teacher 2026-11-09): never a new hand-in
    return (f'<section class="ahjo-lsec ahjo-peer" aria-labelledby="h-peer"><h2 id="h-peer">{icon("people")}{esc(b["u"]["lesson_peer"])}</h2>'
            f'<p>{esc(b["l"]["peer"])}</p></section>')


@lohko("ahjo-miniprojekti")
def _final(b): return final_section(b["c"], b["c"]["code"].lower())


@lohko("ahjo-valipalavihje")
def _snack_hint(b):
    c = b["c"]; sn = c["snacks"]
    return f'<p class="ahjo-plan-note ahjo-snack-hint"><a href="{course_page(c["code"])}#maker-valipalat">{esc(sn["title"])}</a>: {esc(sn["text"].split(". ")[0])}.</p>'


@lohko("ahjo-sivupalsta")
def _side(b):
    d = b["d"]; l = b["c"]["lessons"][b["i"] - 1]; u = d["ui"]; guides = side_guides(d, b["c"], b["i"], b["ref"])
    sts = [f for x in l.get("starters", []) for f in d.get("starters", []) if f["id"] == x]
    starters = (f'<section aria-labelledby="h-start-files"><h2 id="h-start-files">{icon("download")}{esc(u["lesson_starters"])}</h2><ul class="ahjo-lside-list">'
                + "".join(f'<li><a href="{STARTERS_PUB}/{esc(f["file"])}" download>{esc(f["title"])}</a> <span class="ahjo-lside-tag">{esc(f["note"])}</span></li>' for f in sts)
                + '</ul></section>') if sts else ""
    return ('<div class="ahjo-lside">'
            f'<section aria-labelledby="h-needs"><h2 id="h-needs">{icon("box")}{esc(u["lesson_needs"])}</h2><ul class="ahjo-lside-list">' + "".join(f'<li>{esc(x)}</li>' for x in l.get("needs", [])) + '</ul></section>'
            + (f'<section aria-labelledby="h-guide"><h2 id="h-guide">{icon("notebook")}{esc(u["lesson_guide"])}</h2><ul class="ahjo-lside-list">' + "".join(f'<li>{g}</li>' for g in guides) + '</ul></section>' if guides else "")
            + starters
            + f'<section aria-labelledby="h-safe"><h2 id="h-safe">{icon("shield")}{esc(u["lesson_safety"])}</h2>{safety_box(d, l)}</section></div>')


@lohko("ahjo-opettajalle")
def _teacher(b):   # the teacher's preparation and the lesson's timing, folded: the page is the student's
    u, t = b["u"], b["l"]["teacher"]
    return (f'<details class="ahjo-open ahjo-lteacher"><summary>{esc(u["lesson_teacher"])}</summary>'
            f'<p><span class="ahjo-meta-l">{esc(u["lesson_time"])}:</span> {esc(t["time"])}</p><p><span class="ahjo-meta-l">{esc(u["lesson_prep"])}:</span> {esc(t["prep"])}</p></details>')


@lohko("ahjo-tuntiselaus")
def _lesson_pager(b):
    d, c, i, title = b["d"], b["c"], b["i"], b["title"]; u = d["ui"]; m = len(c["lessons"])
    def pg(j, rel, lab):
        if not 1 <= j <= m: return '<span class="ahjo-pager-x" aria-hidden="true"></span>'
        lj = c["lessons"][j - 1]
        return (f'<a class="ahjo-pager-{rel}" href="{lesson_page(c["code"], j)}" rel="{rel}"><span class="ahjo-pager-l">{esc(lab)}</span>'
                f'<span class="ahjo-pager-t">{j}. {esc(lj.get("make") or lj["title"])}</span></a>')
    return (f'<nav class="ahjo-pager" aria-label="{esc(u["lesson_prev"])} / {esc(u["lesson_next"])}">{pg(i - 1, "prev", "← " + u["lesson_prev"])}'
            f'<a class="ahjo-pager-up" href="{course_page(c["code"])}#kortti-{i}">{esc(u["lesson_back"].replace("{t}", title))}</a>{pg(i + 1, "next", u["lesson_next"] + " →")}</nav>')


# --- projects, safety and a guide ------------------------------------------------------------------------------------
@lohko("ahjo-huomio")
def _notice(b): return f'<p class="ahjo-draft" role="note">{icon(b["icon"])}<span>{esc(b["text"])}</span></p>'


@lohko("ahjo-suodatin")
def _filter(b): return filter_bar(b["u"], b["label"], b["key"], b["values"])


@lohko("ahjo-projektit")
def _project_list(b):
    u, items = b["d"]["ui"], b["items"]; sid = b["id"]
    return (f'<section class="ahjo-sec" id="{sid}" aria-labelledby="h-{sid}"><h2 id="h-{sid}">{esc(b["title"])}'
            f' <span class="ahjo-count">{esc(count(u, "projects_count", len(items)))}</span></h2>'
            + (f'<div class="ahjo-proj-grid ahjo-filtered">{"".join(project_card(u, p, b["names"]) for p in items)}</div>' if items else f'<p class="ahjo-empty">{esc(b["empty"])}</p>')
            + '</section>')


@lohko("ahjo-turvaaiheet")
def _safety_list(b):
    d, lang, render_md = b["d"], b["lang"], b["render_md"]; u = d["ui"]; items = []
    for s in d["safety"]:
        st = s.get("status", "valmisteilla")
        text = ""
        if st == "hyvaksytty":
            text = (f'<div class="ahjo-safety-text">{render_md(safety_file(s["id"], lang).read_text())}</div>'
                    f'<p class="ahjo-approved">{esc(u["safety_approved_by"].replace("{who}", s["approved_by"]).replace("{date}", s["date"]))}</p>')
        items.append(f'<li class="ahjo-safety-item" id="{s["id"]}"><div class="ahjo-safety-head"><h2>{esc(s["title"])}</h2>'
                     f'<p class="ahjo-badge{"" if st == "hyvaksytty" else " planned"}">{esc(u["safety_status_" + st])}</p></div>'
                     f'<p class="ahjo-res-text"><span class="ahjo-meta-l">{esc(u["safety_covers"])}:</span> {esc(s["covers"])}</p>{text}</li>')
    return f'<ol class="ahjo-safety">{"".join(items)}</ol>'


@lohko("ahjo-ohje")
def _guide(b):
    """A guide's way back, its draft note and its text: the quick start and Learn more, the figures drawn in the page's language."""
    d, r, gid, lang, render_md = b["d"], b["r"], b["id"], b["lang"], b["render_md"]; u = d["ui"]
    note = (f'<p class="ahjo-draft" role="note">{icon("notebook")}<span><strong>{esc(u["res_draft"])}.</strong> {esc(u["guide_draft_note"])}</span></p>'
            if r["status"] == "draft" else "")
    text, figs = guide_md(gid, lang); body = render_md(text)
    mod = figure_module(gid) if figs else None
    for tok, name in figs.items():
        body = re.sub(rf"(?:<p>)?{tok}(?:</p>)?", lambda m, name=name: f'<div class="fig ahjo-fig">{draw(gid, name, lang, mod)[0]}</div>', body)
    cut = body.find("<h2", body.find("<h2") + 1)               # the quick start is the first section; Learn more is the rest
    if cut > 0:
        body = (f'<section class="ahjo-quick" aria-labelledby="pikastartti">{body[:cut].replace("<h2>", '<h2 id="pikastartti">', 1)}</section>'
                f'<div class="ahjo-more-band"><h2 id="opi-lisaa">{esc(u["guide_more"])}</h2><p>{esc(u["guide_more_lead"])}</p></div>{body[cut:]}')
    back = f'<p class="ahjo-from" hidden><a class="ahjo-cta ahjo-cta-quiet" href="{course_page("AHJO1")}"><span aria-hidden="true">← </span>{esc(u["guide_back"])}</a></p>'
    return back + note + f'<article class="ahjo-guide">{body}</article>'
