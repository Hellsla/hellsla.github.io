"""Every numeric answer field of the built site, tried in a browser (work queue 117.2, QA-05; teacher 2026-12-26, B 1098).

Usage: python scripts/build.py && python scripts/vastauskentat.py [--jobs 4] [--shard k/n] [--out DIR] [--pages GLOB]

For every form.check of site/, site/en/ and site/fi-easy/ (chapters, exams, Sovella, task banks, routines, inquiry), the page's own
handlers are run (form.requestSubmit) with:
  - the value the printed solution states (not data-answer): decimal comma and point, with the field's and the solution's unit,
    the power-of-ten forms, a hyphen and a real minus;
  - a value just inside and just outside the documented tolerance (the larger of 2 %, data-tol and half a unit of data-step);
  - ten times and a tenth of the answer, the wrong sign, each listed typical error (data-mistakes, data-wrong) and its feedback;
  - empty and non-numeric input, a unit of another quantity, another field's answer of the same task;
  - a reload: each typed value comes back to its own field.
The exam pages whose answers are removed until the exam ends (minikokeet, the practice exam) are also ended with every answer
typed in. Routine pages are judged row by row from their instance table, and each card once through the form itself.

A finding is a mismatch between the page and this script's expectation, not yet a proven fault of the page: read it before
acting on it. Severity: P0 a correct answer not accepted or a wrong one accepted, P1 wrong or missing feedback, P2 other.
Writes DIR/result.json (default scripts' git-ignored preview/vastauskentat/) and prints a summary; exit 1 on a P0 or P1.
"""
import argparse, collections, fnmatch, functools, http.server, json, math, multiprocessing, pathlib, re, socketserver, sys, threading, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch

SITE = ROOT / "site"
LANGS = ("", "en", "fi-easy")

# ---- the printed answer (LaTeX source) ----

NUM = re.compile(r"(?:\\pm\s*)?([+\-−]?)\s*(\d+(?:[.,]\d+)?)(?:\s*(?:\\cdot|\\times)\s*10\^\s*\{?\s*([+\-−]?\d+)\s*\}?)?")
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def clean_tex(tex):
    t = tex.replace("{,}", ",").replace("−", "-")
    t = re.sub(r"(?<=\d)(?:\\[,;: ]|~)(?=\d{3}(?!\d))", "", t)   # digit groups
    return t


def unit_text(rest):
    """The unit written after a printed number, as a student types it; None when it is not a plain unit."""
    u = re.sub(r"\\[,;: ]|~|\\!", " ", rest).strip().rstrip(".")
    u = u.replace("\\%", "%").replace("^\\circ", "°").replace("^{\\circ}", "°").replace("\\circ", "°").replace("\\Omega", "Ω").replace("\\mu", "µ")
    u = re.sub(r"\\(?:text|mathrm|textrm|operatorname)\{([^{}]*)\}", r"\1", u)
    u = re.sub(r"\\(?:cdot|times)", "·", u)
    u = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/(\2)", u)
    u = re.sub(r"\^\{?(-?\d+)\}?", lambda m: m.group(1).translate(SUP), u)
    u = u.replace("{", "").replace("}", "").strip()
    u = re.sub(r"\s+", " ", u)
    if re.match(r"·\s*(?!10)\d", u): return None   # "1,54 · 3,6 MJ" is a calculation, not a unit
    if not u or "\\" in u or "$" in u or len(u) > 22 or re.search(r"[,;]| [a-zäö]{4,}", u): return None
    return u


def printed_numbers(tex):
    """The numbers of a printed answer: {sign, digits, exp, value, mantissa, half, mhalf, unit}."""
    out = []
    for seg in re.split(r"=|\\approx|\\leq?\b|\\geq?\b|<|>|\\Rightarrow|\\to\b", clean_tex(tex)):
        seg = seg.strip().lstrip("{(")
        m = NUM.match(seg)
        if m:
            sign, digits, exp = m.group(1).replace("−", "-"), m.group(2).replace(".", ","), m.group(3)
            rest = seg[m.end():]
        else:
            m = re.match(r"([+\-]?)\s*10\^\s*\{?\s*([+\-]?\d+)\s*\}?", seg)
            if not m: continue
            sign, digits, exp, rest = m.group(1), "1", m.group(2), seg[m.end():]
        e = int(exp) if exp is not None else 0
        dec = len(digits.split(",")[1]) if "," in digits else 0
        mant = float(sign + digits.replace(",", "."))
        out.append(dict(sign=sign, digits=digits, exp=None if exp is None else e, value=mant * 10.0 ** e, mant=mant,
                        half=0.5 * 10.0 ** (e - dec), mhalf=0.5 * 10.0 ** -dec, unit=unit_text(rest)))
    return out


def agrees(p, ans, tol):
    """'value' or 'mant' when the printed number states `ans` (within the tolerance or the rounding of its last digit)."""
    t = tol * abs(ans) if ans else tol
    if abs(p["value"] - ans) <= max(t, p["half"] * 1.0001) * (1 + 1e-9): return "value"
    if p["exp"] is not None and abs(p["mant"] - ans) <= max(t, p["mhalf"] * 1.0001) * (1 + 1e-9): return "mant"
    return None


PART_MARK = re.compile(r"(?:^|(?<=[\s>.;:]))([a-h])\)(?=\s)")


def part_piece(text, part):
    marks = list(PART_MARK.finditer(text))
    return " ".join(text[m.end():marks[i + 1].start() if i + 1 < len(marks) else len(text)] for i, m in enumerate(marks) if m.group(1) == part)


def find_printed(sources, ans, tol, unit, part):
    """(number, how, where) of the first printed number that states the answer; the asked part's numbers first, the number whose
    unit is the field's own before another. None when no printed number states it."""
    texs = lambda s: re.findall(r"\$([^$]+)\$", s)
    groups = []
    for where, text in sources:
        if part and part_piece(text, part): groups.append((where, texs(part_piece(text, part))))
        groups.append((where, texs(text)))
    norm = lambda u: re.sub(r"[\s·*]", "", (u or "").translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")).replace("^", "").replace("{,}", ","))
    for where, ts in groups:
        found = [(p, h, where) for t in ts for p in printed_numbers(t) for h in [agrees(p, ans, tol)] if h]
        if found:
            found.sort(key=lambda f: (f[1] != "value", abs((f[0]["value"] if f[1] == "value" else f[0]["mant"]) - ans) > 0.02 * abs(ans), norm(f[0]["unit"]) != norm(unit)))
            return found[0]
    return None


# ---- typed forms ----

def num(x, sep=","):
    s = repr(float(f"{x:.12g}"))
    if s.endswith(".0"): s = s[:-2]
    return s.replace(".", sep)


def p10_unit(unit):
    return bool(re.match(r"\s*(?:·\s*)?10\s*[⁻⁺^⁰¹²³⁴⁵⁶⁷⁸⁹]", unit or ""))


def correct_forms(p, how, ans, unit, lang):
    """(label, typed, severity when not accepted) of the printed value written the ways a student writes it."""
    out = []
    if unit and ("$" in unit or "\\" in unit): unit = unit_text(unit.replace("$", "")) or ""   # a LaTeX unit: as the student sees it
    neg = p["sign"] == "-"
    minus = ["-", "−"] if neg else [""]
    exp = p["exp"]
    seps = [("comma", ","), ("point", ".")]
    for mn in minus:
        tag = "" if not neg else (" hyphen" if mn == "-" else " real minus")
        for sname, sep in seps:
            d = p["digits"].replace(",", sep)
            if exp is None or (how == "mant"):
                bare = mn + d
            else:
                bare = f"{mn}{d} · 10^{exp}"
            out.append((f"{sname}{tag}", bare, "P0"))
        d = p["digits"]
        bare = mn + d if exp is None or how == "mant" else f"{mn}{d}·10^{exp}"
        if unit:
            out.append(("field unit" + tag, f"{bare} {unit}", "P0"))
            if not re.match(r"[\d·]", unit): out.append(("field unit, no space" + tag, f"{bare}{unit}", "P1"))
            if exp is None and p10_unit(unit):   # the field's unit carries the power: the whole quantity written out
                m = re.match(r"\s*·?\s*10\s*([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)\s*(.*)$", unit)
                if m:
                    e10 = m.group(1).translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+"))
                    out.append(("the field's power written out" + tag, f"{bare}·10^{e10} {m.group(2)}".strip(), "P0"))
        if p["unit"] and p["unit"] != unit and how == "value":
            out.append(("solution unit" + tag, f"{bare} {p['unit']}", "P0"))
        if exp is not None:
            sup = str(exp).translate(SUP)
            pu = "" if how == "value" else " " + (p["unit"] or "")
            if how == "value" or p["unit"]:
                for name, form in (("·10^", f"{mn}{d} · 10^{exp}"), ("×10^{}", f"{mn}{d}×10^{{{exp}}}"), ("*10^", f"{mn}{d}*10^{exp}"),
                                   ("e", f"{mn}{d}e{exp}"), ("10 superscript", f"{mn}{d} · 10{sup}"), ("x 10^", f"{mn}{d} x 10^{exp}")):
                    out.append((f"power {name}{tag}", (form + pu).strip(), "P0"))
            if how == "value" and 1e-6 <= abs(p["value"]) < 1e7:
                out.append(("plain decimal of a power" + tag, mn + num(abs(p["value"])), "P0"))
    return out


# ---- the page ----

COLLECT = r"""async () => {
  const doc = new DOMParser().parseFromString(await (await fetch(location.href)).text(), 'text/html');
  const src = (f) => {
    const out = [];
    if (f.classList.contains('long-check')) {
      const part = f.closest('li').querySelector('.part-id').textContent.replace(')', '').trim(), task = f.closest('.practice-task');
      const h = [...task.querySelectorAll('details.reveal h4.sol-part')].find((x) => x.textContent.trim() === part + ')');
      for (let n = h && h.nextElementSibling; n && !n.matches('h4.sol-part'); n = n.nextElementSibling) {
        const a = n.querySelector('[data-step=vastaus], [data-step=answer]') || (n.querySelector('.sol-answer') && n.querySelector('.sol-answer').closest('.sol-step'));
        if (a) { out.push(['reveal', a.textContent]); break; }
      }
      return { out, part: null, text: f.closest('li').querySelector('.part-text').textContent, host: task.id + ':' + part };
    }
    const host = f.closest('.numeric') || f.closest('#exercises li[id]') || f.parentElement;
    const box = host.querySelector('details.answer > p');
    if (box) out.push(['answer box', box.textContent]);
    const sol = host.querySelector('details.solution');
    if (sol) {
      const a = sol.querySelector('.sol-answer');   // the answer step, whatever its key in the page's language
      const step = (a && a.closest('.sol-step')) || sol.querySelector('[data-step=vastaus], [data-step=answer]') || sol;
      out.push(['solution', step.textContent]);
    }
    const act = f.closest('#exercises li[id], .activity[id], section.practice-task[id], [id]');
    const task = f.closest('#exercises li[id]') || f.closest('.numeric') || act;
    const text = [...task.querySelectorAll(':scope > p.task, :scope > p.ask, :scope > p.more, :scope > .task')].map((x) => x.textContent).join('\n');
    return { out, part: f.dataset.part || null, text, host: act ? act.id : '' };
  };
  const raw = [...doc.querySelectorAll('form.check')];
  const L = JSON.parse((document.getElementById('fl-strings') || { textContent: '{}' }).textContent).js || {};
  document.querySelectorAll('details').forEach((d) => { d.open = true; });
  document.querySelectorAll('.task-closed').forEach((t) => t.classList.remove('task-closed'));   // the unit pages' folded task cards
  const live = [...document.querySelectorAll('form.check')];
  return { strings: L, judge: !!window.flJudge, live: live.length, forms: raw.map((f, i) => {
    const l = live.find((x) => x.querySelector('input') && x.getAttribute('data-answer') === f.getAttribute('data-answer') && x.querySelector('input').getAttribute('aria-describedby') === f.querySelector('input').getAttribute('aria-describedby') && !x.dataset.vk);
    if (l) l.dataset.vk = i;
    const vis = l ? [l.querySelector('input'), l.querySelector('button')].map((e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; }) : [false, false];
    const u = f.dataset.unit ? window.flUnit(f.dataset.unit) : null;
    return { d: Object.assign({}, f.dataset), unitKind: u ? u.kind : 'unread', expq: !!f.closest('.exp-question'), long: f.classList.contains('long-check'), found: !!l, visible: vis[0] && vis[1],
             mode: l ? l.querySelector('input').getAttribute('inputmode') : null, src: src(f) };
  }) };
}"""

RUN = r"""(probes) => { document.body.style.display = 'none'; const got = probes.map(([i, typed]) => {   // hidden: a submit does not lay the whole opened page out again
  const f = document.querySelector(`form.check[data-vk="${i}"]`), input = f.querySelector('input'), out = f.querySelector('output');
  out.textContent = ''; delete out.dataset.state;
  input.value = typed; f.requestSubmit();
  return [out.dataset.state || '', out.textContent];
}); document.body.style.display = ''; return got; }"""


def plain_prefix(feedback):
    return re.split(r"[$*\[\\]", feedback)[0].strip()


class Page:
    """One page's fields, their probes and what came back."""

    def __init__(self, rel, lang, data):
        self.rel, self.lang, self.L = rel, lang, data["strings"]
        self.findings, self.probes, self.expect, self.unchecked = [], [], [], []
        self.fields = data["forms"]

    def add(self, sev, i, kind, detail, typed=None, got=None):
        f = self.fields[i] if i is not None else None
        self.findings.append(dict(sev=sev, page=self.rel, lang=self.lang, task=f and f["src"]["host"], field=i, kind=kind,
                                  detail=detail, typed=typed, got=got,
                                  answer=f and f["d"].get("answer"), unit=f and f["d"].get("unit"), tol=f and f["d"].get("tol"), step=f and f["d"].get("step")))

    def probe(self, i, label, typed, check, sev):
        self.probes.append((i, typed))
        self.expect.append((i, label, typed, check, sev))

    def plan(self):
        L = self.L
        msg = lambda k, **v: re.sub(r"\{\{(\w+)\}\}", lambda m: str(v.get(m.group(1), m.group(0))), L.get(k, k))
        retry = {msg("check_retry"), msg("check_give_up"), msg("check_magnitude")}
        is_ok = lambda s, t: s == "ok" or f"state {s!r}: {t}"
        not_ok = lambda s, t: s in ("no", "close") or f"state {s!r}: {t}"
        hint = lambda s, t: (s == "hint" and t == msg("check_number")) or f"state {s!r}: {t}"
        hosts = collections.defaultdict(list)
        for i, f in enumerate(self.fields):
            d, src = f["d"], f["src"]
            if not f["found"]: self.add("P0", i, "field missing", "the field of the page's source is not on the page after its scripts"); continue
            ans, tol, step = float(d["answer"]), float(d.get("tol") or 0.02), float(d.get("step") or 0)
            unit, exact = d.get("unit", ""), d.get("exact") == "1"
            mistakes, wrong = json.loads(d.get("mistakes") or "[]"), json.loads(d.get("wrong") or "[]")
            accept = 0 if exact else (max(tol, step / 2) if ans == 0 else max(0.02 * abs(ans), tol * abs(ans), step / 2))
            if not f["visible"] and not f["expq"]: self.add("P1", i, "field not visible", "input or button has no size with every box open")
            if ans < 0 and f["mode"] == "decimal": self.add("P1", i, "no minus key", "negative answer, inputmode=decimal (an iPhone's pad has no minus)")
            hit = find_printed(src["out"], ans, tol, unit, src["part"])
            f["hit"] = hit
            hosts[src["host"].split(":")[0]].append(i)
            part_ok = msg("correct_part", part=(d.get("part") or "").upper()) if d.get("part") and d.get("compare") else None
            if hit is None:
                self.add("P2", i, "printed answer not read", f"no printed number states data-answer {ans:g}: {[s[1][:160] for s in src['out']]}")
                value = num(ans)
                self.probe(i, "data-answer itself", value, is_ok, "P0")
            else:
                p, how, where = hit
                if how == "mant" and not p10_unit(unit) and not p["unit"] and "10" not in unit:
                    self.add("P1", i, "printed power not in the field", f"the printed answer is a mantissa times 10^{p['exp']} but the field's unit {unit!r} carries no power of ten")
                forms = correct_forms(p, how, ans, unit, self.lang)
                value = forms[0][1]
                for label, typed, sev in forms:
                    def check(s, t, part_ok=part_ok):
                        if s == "ok":
                            if part_ok and not t.startswith(part_ok): return f"feedback does not name the part: {t}"
                            return True
                        return f"state {s!r}: {t}"
                    # a printed unit the table cannot read gets "leave the unit out": no rejection, but not accepted either
                    self.probe(i, f"printed value ({where}), {label}", typed, check, sev)
            # tolerance edges
            if exact:
                self.probe(i, "exact: itself", num(ans), is_ok, "P0")
                for x in (ans + 1, ans - 1): self.probe(i, "exact: off by one", num(x), not_ok, "P0")
            else:
                for side in (1, -1):
                    self.probe(i, "just inside tolerance", num(ans + side * accept * 0.97), is_ok, "P0")
                    self.probe(i, "just outside tolerance", num(ans + side * accept * 1.03), not_ok, "P0")
            # listed typical errors
            def own(v):   # the task's own feedback the page should show for v (inquiry.js part 4)
                return next((m for m in mistakes if abs(v - m["value"]) <= (tol if m["value"] == 0 else tol * abs(m["value"])) * (0 if exact else 1) * (1 + 1e-9)), None)

            def feedback_is(m, s, t, want=plain_prefix):
                pre = want(m["feedback"])
                if s == "no" and (t.startswith(pre) if pre else t not in retry): return True
                return f"state {s!r}: {t} (listed: {m['feedback'][:120]})"
            for k, m in enumerate(mistakes):
                v = float(m["value"])
                if abs(v - ans) <= accept * (1 + 1e-9) :
                    self.probe(i, f"typical error {k} (inside the accept band)", num(v), not_ok, "P0"); continue
                self.probe(i, f"typical error {k}", num(v), functools.partial(feedback_is, m), "P1")
                if m["value"] and hit:
                    digits = max(2, len(hit[0]["digits"].replace(",", "").lstrip("0")) or 2)
                    r = float(f"{v:.{digits - 1}e}")
                    if r != v and abs(r - ans) > accept:
                        self.probe(i, f"typical error {k} rounded to {digits} figures", num(r), functools.partial(feedback_is, own(r) or m), "P2")
            # ten times, a tenth, wrong sign
            if ans != 0:
                for label, v, key in (("ten times", ans * 10, "magnitude"), ("a tenth", ans / 10, "magnitude"), ("wrong sign", -ans, "sign")):
                    m = own(v)
                    if m: self.probe(i, label + " (a listed error)", num(v), functools.partial(feedback_is, m), "P1")
                    else:
                        want = msg("check_mistake_" + key)
                        self.probe(i, label, num(v), lambda s, t, want=want: (s == "no" and t == want) or f"state {s!r}: {t} (expected: {want})", "P1")
                    if label == "wrong sign" and ans < 0: self.probe(i, "wrong sign typed without minus", num(-ans), not_ok, "P0")
            # derived typical errors (virhe engine): first and second hit, as the engine counts them
            hits = collections.Counter()
            for w in wrong:
                v = float(w["v"])
                for round_ in (1, 2):
                    rel = max(0.02, tol)
                    near = [x for x in wrong if abs(v - x["v"]) <= max(rel * abs(x["v"]), step / 2) * (1 + 1e-9)]
                    ids = {x["id"] for x in near}
                    want = None
                    if len(ids) == 1 and abs(v - ans) > max(0.05 * abs(ans), step / 2) and not own(v):
                        k = ids.pop(); hits[k] += 1
                        stage = min(2, hits[k] - max([1] + [x.get("n", 1) for x in near]) + 1)
                        if stage >= 1: want = L.get(f"virhe_{k}_{stage}")

                    def check(s, t, want=want):
                        if s == "ok": return f"state 'ok': {t}"
                        if want and t != want: return f"state {s!r}: {t} (expected: {want[:80]})"
                        return True
                    self.probe(i, f"derived error {w['id']} try {round_}", num(v), check, "P0" if abs(v - ans) <= accept else "P1")
            for typed in ("", "   ", "abc", "kaksi", "2/3", "1,2,3", "?"):
                self.probe(i, "empty or not a number", typed, hint, "P1")
            if unit and not exact and f["unitKind"] not in ("si", "offset"):
                self.unchecked.append((self.rel, self.lang, src["host"], unit, f["unitKind"]))
            if unit and not exact and f["unitKind"] in ("si", "offset"):
                other = "kg" if not re.search(r"(^|[^a-zA-Z])(kg|g|t|u)($|[^a-zA-Z])", unit) else "s"
                self.probe(i, f"unit of another quantity ({other})", f"{value} {other}", not_ok, "P1")
        # another field of the same task: its own key only
        for host, ids in hosts.items():
            for i in ids:
                for j in ids:
                    hj = self.fields[j]["hit"]
                    if i == j or not hj or hj[1] != "value": continue
                    a, d = float(self.fields[i]["d"]["answer"]), self.fields[i]["d"]
                    band = max(0.05 * abs(a), float(d.get("tol") or 0.02) * abs(a), float(d.get("step") or 0) / 2)
                    b = hj[0]["value"]
                    if abs(b - a) > band * 1.05:
                        self.probe(i, f"the answer of field {j} of the same task", num(b), not_ok, "P0")

    def results(self, got):
        for (i, label, typed, check, sev), (state, text) in zip(self.expect, got):
            r = check(state, text)
            if r is not True:
                if "solution unit" in label and state == "hint": sev = "P2"
                if label in ("ten times", "a tenth") and text == self.L.get("check_mistake_kelvin"): sev = "P2"   # the factor happens to differ by about 273
                self.add(sev, i, label, r, typed, [state, text[:200]])


def open_page(ctx, base, rel, errors, block=()):
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errors.append(f"{rel}: {e}"))
    pg.route("**/*", lambda r: r.abort() if (not r.request.url.startswith(base) or r.request.resource_type in ("media", "image", "font")
                                              or any(r.request.url.split("?")[0].endswith(b) for b in block)) else r.continue_())
    pg.set_default_timeout(120000)
    pg.goto(base + rel, wait_until="load")
    return pg


def lesson_page(browser, base, rel, lang, out):
    errors = []
    ctx = browser.new_context(viewport={"width": 1280, "height": 900})
    pg = open_page(ctx, base, rel, errors, block=("/koetila.js", "p5.min.js", "sim.js", "-sim.js", "sim-embed.js", "readaloud.js"))   # simulations do not touch a field; the exam mode has its own run below
    data = pg.evaluate(COLLECT)
    P = Page(rel, lang, data)
    if not data["judge"]: P.add("P0", None, "no answer check", "window.flJudge is not defined on the page")
    if data["live"] != len(data["forms"]): P.add("P2", None, "field count", f"{len(data['forms'])} fields in the source, {data['live']} on the page")
    P.plan()
    P.results(pg.evaluate(RUN, P.probes))
    # one field through the keyboard as a student does it
    first = next((i for i, f in enumerate(P.fields) if f["visible"] and f.get("hit")), None)
    if first is not None:
        p, how, _ = P.fields[first]["hit"]
        typed = correct_forms(p, how, 0, "", lang)[0][1]
        box = pg.locator(f'form.check[data-vk="{first}"]')
        try:
            box.locator("input").fill(""); box.locator("input").press_sequentially(typed, timeout=10000); box.locator("input").press("Enter")
            state = box.locator("output").get_attribute("data-state")
            if state != "ok": P.add("P0", first, "typed with the keyboard", f"state {state!r}", typed)
        except Exception as e:
            P.add("P1", first, "typed with the keyboard", str(e).splitlines()[0], typed)
    # reload: every field keeps its own value
    ids = [i for i, f in enumerate(P.fields) if f["found"]]
    pg.evaluate("() => localStorage.clear()"); pg.reload(wait_until="load")
    before = pg.evaluate("""() => [...document.querySelectorAll('form.check')].map((f, i) => { const x = f.querySelector('input'); x.value = i + ',5';
        x.dispatchEvent(new Event('input', { bubbles: true })); return x.value; })""")
    pg.reload(wait_until="load")
    after = pg.evaluate("() => [...document.querySelectorAll('form.check')].map((f) => f.querySelector('input').value)")
    for n, (a, b) in enumerate(zip(before, after)):
        if a != b: P.add("P1", None, "reload", f"field number {n + 1} of the page: typed {a!r}, after a reload {b!r}")
    for e in errors: P.add("P1", None, "script error", e)
    ctx.close()
    if 'id="koetila"' in (SITE / rel).read_text(): exam_end(browser, base, rel, P)
    out["findings"] += P.findings
    out["fields"].append(dict(page=rel, lang=lang, total=len(P.fields), tried=sum(f["found"] for f in P.fields), read=sum(bool(f.get("hit")) for f in P.fields),
                              long=sum(f["long"] for f in P.fields)))
    out["probes"] += len(P.probes)
    out["unchecked"] += P.unchecked
    out["exam"] += getattr(P, "exam_tried", 0)


def exam_end(browser, base, rel, P):
    """The exam ended with the printed answer in every short task's field: the page's own grading says what it accepts."""
    errors = []
    ctx = browser.new_context()
    pg = open_page(ctx, base, rel, errors)
    spec = json.loads(pg.eval_on_selector("#koetila", "(e) => e.dataset.spec"))
    want = {}
    for i, f in enumerate(P.fields):
        if not f.get("hit") or f["long"]: continue
        want[f["src"]["host"]] = correct_forms(f["hit"][0], f["hit"][1], 0, "", P.lang)[0][1]
    pg.evaluate("""([spec, want]) => {
      const rec = { state: 'ended', start: Date.now() - 60000, end: Date.now(), tick: Date.now(), spent: 1000, paused: false, cur: null, times: {}, reason: 'user',
                    chosen: spec.tasks.map((t) => t.id), wrote: {}, ans: {}, res: {} };
      spec.tasks.forEach((t) => { const c = document.getElementById(t.id); if (!c || !(t.id in want)) return;
        const all = [...c.querySelectorAll('input[type=text], input[type=radio], textarea, .kt-num input')].filter((x) => !x.closest('.sa-rate, .pad, [class^="pad-"], [class*=" pad-"], .kt-row'));
        const n = all.findIndex((x) => x.closest('form.check, .kt-num')); if (n >= 0) rec.ans[t.id] = { [n]: want[t.id] }; });
      localStorage.setItem('ruukkilabra:fy9-koetila', JSON.stringify({ v: 1, exams: { [spec.id]: rec } }));
    }""", [spec, want])
    # the fields' places are counted on the locked page (as the exam was answered), which has the same order of controls
    pg.reload(wait_until="load")
    pg.wait_for_timeout(2800)
    got = pg.evaluate("""(ids) => ids.map((id) => { const c = document.getElementById(id), f = c && c.querySelector('form.check');
        return f ? [f.querySelector('input').value, f.querySelector('output').dataset.state || ''] : null; })""", list(want))
    for (tid, typed), r in zip(want.items(), got):
        i = next(i for i, f in enumerate(P.fields) if f["src"]["host"] == tid)
        short = any(t["id"] == tid and t.get("kind") == "short" for t in spec["tasks"])
        if short and (r is None or r[1] != "ok"): P.add("P0", i, "exam ended", f"the printed answer typed before the exam ended reads {r}", typed)
        P.exam_tried = getattr(P, "exam_tried", 0) + bool(short)
    for e in errors: P.add("P1", None, "script error (exam)", e)
    ctx.close()


ROWS = r"""() => {
  const D = JSON.parse(document.getElementById('rutiini-data').textContent), R = window.flRutiini, out = { fields: 0, rows: 0, probes: 0, bad: [] };
  const plain = (s) => R.format(s, D.lang).replace(/\{,\}/g, ',').replace(/\\,/g, ' ').replace(/\\cdot10\^\{(-?\d+)\}/g, ' · 10^$1');
  D.cards.forEach((c) => c.varianttia.forEach((v) => {
    if (Array.isArray(v.vaihtoehdot)) return;
    out.fields += 1;
    const exact = v.tarkistus === 'tarka' || v.tarkistus === 'tarkka', unit = v.yksikko === '1' ? '' : v.yksikko;
    v.rivit.forEach((row, n) => {
      const [, , ans, , errs] = row, A = Number(ans), step = R.step(ans), tol = exact ? 0 : 0.02;
      out.rows += 1;
      const run = (label, typed, want, sev) => {
        out.probes += 1;
        const j = window.flJudge(typed, A, tol, v.yksikko, step, exact), s = j ? j.state : 'hint';
        const good = want === 'ok' ? s === 'ok' : want === 'hint' ? s === 'hint' : want === 'notok' ? s !== 'ok' : s === 'no' && j.mistake === want;
        if (!good) out.bad.push({ sev, task: c.id + ':' + v.id, kind: label, typed, detail: `row ${n}, answer ${ans} ${v.yksikko}: state ${s} ${j && j.mistake || ''}` });
      };
      const p = plain(ans);
      const forms = [p, p.replace(',', '.')];
      if (p.startsWith('-')) forms.push(p.replace('-', '−'));
      forms.forEach((f) => { run('printed value', f, 'ok', 'P0'); if (unit) run('printed value with unit', f + ' ' + unit, 'ok', 'P0'); });
      (errs || []).forEach(([id, a]) => run('typical error ' + id, plain(a), 'notok', 'P0'));
      if (A !== 0) { if (!exact) { run('ten times', String(A * 10), 'notok', 'P0'); run('a tenth', String(A / 10), 'notok', 'P0'); } run('wrong sign', String(-A), 'notok', 'P0'); }
    });
    ['', 'abc', '2/3'].forEach((t) => { out.probes += 1; if (window.flJudge(t, 1, 0.02, v.yksikko, 0, false) !== null) out.bad.push({ sev: 'P1', task: c.id + ':' + v.id, kind: 'not a number', typed: t, detail: 'read as a number' }); });
  }));
  return out;
}"""

CARD = r"""() => {
  const D = JSON.parse(document.getElementById('rutiini-data').textContent), R = window.flRutiini, J = D.js || {}, out = { bad: [], cards: 0 };
  document.querySelectorAll('.rutiini-kortti').forEach((card) => {
    const C = D.cards.find((x) => x.id === card.dataset.id), seen = new Set(), numeric = C.varianttia.filter((v) => !Array.isArray(v.vaihtoehdot)).length;
    for (let k = 0; k < 200 && seen.size < numeric; k++, card.querySelector('.rutiini-uusi').click()) {
      const f = card.querySelector('form.check');
      if (f.dataset.valinta) continue;
      const text = card.querySelector('.rutiini-teksti').textContent;
      const v = C.varianttia.find((x) => !seen.has(x.id) && !Array.isArray(x.vaihtoehdot) && x.rivit.some((r) => r[2] === f.dataset.answer) && x.yksikko === f.dataset.unit);
      if (!v) continue;
      seen.add(v.id); out.cards += 1;
      const input = f.querySelector('input'), o = f.querySelector('output');
      const plain = R.format(f.dataset.answer, D.lang).replace(/\{,\}/g, ',').replace(/\\,/g, ' ').replace(/\\cdot10\^\{(-?\d+)\}/g, ' · 10^$1');
      const run = (typed, state, label) => { input.value = typed; f.requestSubmit(); if (o.dataset.state !== state) out.bad.push({ sev: 'P0', task: C.id + ':' + v.id, kind: 'card: ' + label, typed, detail: `state ${o.dataset.state}: ${o.textContent}` }); };
      run('abc', 'hint', 'not a number');
      const row = v.rivit.find((r) => r[2] === f.dataset.answer && (r[4] || []).length);
      if (row) row[4].forEach(([id, a]) => { input.value = a; f.requestSubmit(); if (o.dataset.state === 'ok') out.bad.push({ sev: 'P0', task: C.id + ':' + v.id, kind: 'card: typical error accepted', typed: a, detail: id }); });
      run(plain, 'ok', 'printed value');
      if (card.querySelector('details.solution').hidden) out.bad.push({ sev: 'P2', task: C.id + ':' + v.id, kind: 'card: solution stays hidden', typed: plain, detail: '' });
    }
    if (seen.size < numeric) out.bad.push({ sev: 'P2', task: C.id, kind: 'card: variants not drawn', typed: '', detail: `${seen.size}/${numeric}` });
  });
  return out;
}"""


def rutiini_page(browser, base, rel, lang, out):
    errors = []
    ctx = browser.new_context()
    pg = open_page(ctx, base, rel, errors)
    r, c = pg.evaluate(ROWS), pg.evaluate(CARD)
    for b in r["bad"] + c["bad"]: out["findings"].append(dict(b, page=rel, lang=lang, got=None, answer=None, unit=None, tol=None, step=None))
    for e in errors: out["findings"].append(dict(sev="P1", page=rel, lang=lang, task=None, kind="script error", detail=e, typed=None))
    out["routines"].append(dict(page=rel, lang=lang, variants=r["fields"], rows=r["rows"], cards=c["cards"]))
    out["probes"] += r["probes"]
    ctx.close()


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


class Server(http.server.ThreadingHTTPServer):
    def handle_error(self, request, client_address): pass   # the browser drops a request the script aborts


def shard(args):
    pages, port = args
    from playwright.sync_api import sync_playwright
    out = dict(findings=[], fields=[], routines=[], probes=0, unchecked=[], exam=0)
    base = f"http://127.0.0.1:{port}/"
    with sync_playwright() as pw:
        browser = launch(pw)
        for rel in pages:
            lang = rel.split("/")[0] if "/" in rel else "fi"
            t = time.time()
            try:
                (rutiini_page if "rutiinit" in rel else lesson_page)(browser, base, rel, lang, out)
            except Exception as e:
                out["findings"].append(dict(sev="P1", page=rel, lang=lang, task=None, kind="page not tried", detail=str(e)[:500], typed=None))
            print(f"{rel} {time.time() - t:.1f}s", flush=True)
        browser.close()
    return out


def pages_with_fields(pattern):
    out = []
    for d in LANGS:
        for p in sorted((SITE / d).glob("*.html")):
            rel = str(p.relative_to(SITE))
            if pattern and not fnmatch.fnmatch(rel, pattern): continue
            h = p.read_text()
            if re.search(r'<form class="check[ "]', h) or 'id="rutiini-data"' in h: out.append((rel, len(h)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--out", default=str(ROOT / "preview" / "vastauskentat"))
    ap.add_argument("--pages", default="")
    ap.add_argument("--shard", default="", help="k/n: only that slice of the pages, for parallel CI jobs")
    a = ap.parse_args()
    start = time.time()
    pages = pages_with_fields(a.pages)
    if not pages: sys.exit("no page with an answer field: build the site first (python scripts/build.py)")
    if a.shard:
        k, n = map(int, a.shard.split("/")); pages = sorted(pages, key=lambda x: -x[1])[k - 1::n]
    server = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    shards = [[] for _ in range(a.jobs)]
    load = [0] * a.jobs
    for rel, size in sorted(pages, key=lambda x: -x[1]):   # the largest first, to the least loaded shard
        k = load.index(min(load)); shards[k].append(rel); load[k] += size
    with multiprocessing.get_context("spawn").Pool(a.jobs) as pool:
        parts = pool.map(shard, [(s, server.server_port) for s in shards])
    res = dict(findings=[], fields=[], routines=[], probes=0, unchecked=[], exam=0, pages=len(pages), seconds=round(time.time() - start))
    for p in parts:
        for k in ("findings", "fields", "routines", "unchecked"): res[k] += p[k]
        res["probes"] += p["probes"]; res["exam"] += p["exam"]
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    (out / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    by = collections.Counter((f["sev"], f["kind"].split(",")[0]) for f in res["findings"])
    for (sev, kind), n in sorted(by.items()): print(f"{sev} {n:6d} {kind}")
    print(f"{res['pages']} pages, {sum(f['tried'] for f in res['fields'])}/{sum(f['total'] for f in res['fields'])} fields, "
          f"{sum(r['variants'] for r in res['routines'])} routine variants ({sum(r['rows'] for r in res['routines'])} rows), "
          f"{res['probes']} probes, {res['seconds']} s -> {out / 'result.json'}")
    sys.exit(1 if any(f["sev"] in ("P0", "P1") for f in res["findings"]) else 0)


if __name__ == "__main__":
    main()
