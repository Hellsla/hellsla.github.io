"""Motion frames of a simulation for the reviewers (work queue 93, teacher 2026-12-15 "2 ok", B 445).

screenshot.py captured a simulation only in its initial state (t = 0); a reviewer who cannot run the page could not see
the motion and failed a lesson with "verification incomplete" (fy1-6, #1441). capture(...) runs the sim on a fresh page
and takes extra captures while it runs: at 25 %, 50 % and 100 % of one run (sim-t25-<w>, sim-t50-<w>, sim-t100-<w>);
the initial state stays the existing sim-<w> capture (t0). Only captures are added: no page, text or sim changes.

How a sim is driven, with no per-sim code (every sim has window.simState and its buttons in #sim-root):
  1. free     simState changes with no click (a sim that moves on its own): one window of FREE_S seconds;
  2. button   the first button in #sim-root whose click makes simState.running true, or simState change twice in a row
              (a reset button changes nothing at the start, so "Alusta" before "Pudota" is skipped);
  3. none     nothing moves (a static sim, or one that is only dragged): no frames, and the list says so.
The length of a run D is measured once: until simState.running is false, or until simState has not changed for
SETTLE_S seconds, at most CAP_S. The frames are taken at 0.25·D, 0.5·D and D after the click; each row of shots.md
carries the simState numbers (t, running, ...) read when the frame was taken, so the reviewer sees what the frame is.

capture(pg, reload, shot, widths_cache) takes a page positioned at the sim, a reload() that brings the sim back to its
initial state and shot(name, what) that saves the capture of #sim; it returns (rows taken, note)."""
import json, time

VERSION = 2        # in screenshot.py's stamp: a change of how the frames are taken makes `--if-stale` capture again
FRACTIONS = (25, 50, 100)
CAP_S = 8.0        # the longest run measured
FREE_S = 4.0       # the window of a sim that moves on its own
SETTLE_S = 0.8     # simState unchanged this long: the run is over (a sim with no running flag)
MIN_S = 1.0        # a run shorter than this is stretched to it (the frames would be one frame apart)
SKIP = ("labels",)

SNAP_JS = """() => { const s = window.simState; if (!s || typeof s !== 'object') return null; const o = {};
  for (const k of Object.keys(s)) { if (k === 'labels') continue; const v = s[k];
    if (typeof v === 'number' || typeof v === 'boolean' || typeof v === 'string') o[k] = v;
    else if (v && typeof v === 'object') { try { o[k] = JSON.stringify(v).slice(0, 300); } catch (e) {} } }
  return o; }"""


def snap(pg):
    return pg.evaluate(SNAP_JS)


def changed(a, b):
    return a is not None and b is not None and a != b


def _num(v):
    return round(v, 3) if isinstance(v, float) else v


def brief(s):
    """The simState numbers that say what a frame shows: every top-level number and boolean, at most 10."""
    if not s: return ""
    items = [f"{k}={_num(v)}" for k, v in s.items() if isinstance(v, (int, float, bool)) and not isinstance(v, str)]
    return ", ".join(items[:10])


def buttons(pg):
    return pg.locator("#sim-root button:visible")


def settle(pg, ms=150):
    pg.wait_for_timeout(ms)


def find_driver(pg, reload):
    """'free', a button index or None (module docstring); the page is reloaded to its initial state afterwards."""
    s0 = snap(pg)
    if s0 is None: return None
    pg.wait_for_timeout(450); s1 = snap(pg)
    if changed(s0, s1): return "free"
    n = min(buttons(pg).count(), 5)
    for i in range(n):
        reload()
        a = snap(pg)
        buttons(pg).nth(i).click(); settle(pg)
        b = snap(pg)
        if b is not None and b.get("running") is True and (a or {}).get("running") is not True: return i
        pg.wait_for_timeout(300); c = snap(pg)
        if changed(a, b) and changed(b, c): return i
    return None


def start(pg, driver):
    if driver != "free": buttons(pg).nth(driver).click()


def measure(pg, driver, reload):
    """The length of one run in seconds (module docstring)."""
    if driver == "free": return FREE_S
    reload(); start(pg, driver)
    t0 = time.monotonic(); last = t0; prev = snap(pg); seen_running = bool((prev or {}).get("running"))
    while time.monotonic() - t0 < CAP_S:
        pg.wait_for_timeout(100); cur = snap(pg); now = time.monotonic()
        if cur is not None and cur.get("running") is True: seen_running = True
        if seen_running and cur is not None and cur.get("running") is False: return max(now - t0, MIN_S)
        if changed(prev, cur): last = now
        elif not seen_running and now - last >= SETTLE_S: return max(last - t0, MIN_S)
        prev = cur
    return CAP_S


def capture(pg, reload, shot, cache=None):
    """Takes the motion frames; returns (frames: [(name suffix, what)], note). cache: a dict shared by the widths of one
    page, so the driver and the length of the run are found once."""
    cache = {} if cache is None else cache
    reload()
    if "driver" not in cache:
        cache["driver"] = find_driver(pg, reload)
        cache["D"] = measure(pg, cache["driver"], reload) if cache["driver"] is not None else 0
    driver, D = cache["driver"], cache["D"]
    if driver is None:
        return [], "motion: none found (simState does not change by itself or after any button): only the initial state is captured"
    reload(); label = None if driver == "free" else buttons(pg).nth(driver).inner_text(); start(pg, driver); t0 = time.monotonic(); frames = []
    capped = driver != "free" and D >= CAP_S - 1e-9           # the run was longer than we measure: the last frame is not its end

    def pause_button():
        """The index of the play button now (its label changed at the start: "Tauko"): found by that label among the visible buttons, never by its old place; None when not exactly one."""
        if driver == "free": return None
        texts = buttons(pg).all_inner_texts()
        if driver >= len(texts) or texts[driver] == label: return None
        hits = [i for i, t in enumerate(texts) if t == texts[driver]]
        return hits[0] if len(hits) == 1 else None

    for f in FRACTIONS:
        target = D * f / 100 + (0.2 if f == 100 else 0)          # the last frame after the run has ended
        while time.monotonic() - t0 < target: pg.wait_for_timeout(40)
        el = time.monotonic() - t0
        paused, pb = False, pause_button()
        if pb is not None and f != 100 and (snap(pg) or {}).get("running") is True:      # only a button that became "Tauko": another would restart the run
            buttons(pg).nth(pb).click(); settle(pg, 60)                           # the frame shows one state, not the sim running on while it is saved
            paused = (snap(pg) or {}).get("running") is False
            if not paused: buttons(pg).nth(pb).click()                            # it did not pause: undo the click and capture the sim running
        s = snap(pg)
        if paused: state = "paused"
        elif f != 100: state = "running, not paused: the picture can be up to about 0.5 s after these numbers"
        elif driver == "free": state = f"free-running, the last of a {D:.0f} s window"
        elif capped: state = f"capped at {CAP_S:.0f} s: the run may go on"
        elif (s or {}).get("running") is True: state = "still running at the end of the measured run"
        else: state = "after the end of the run"
        frames.append((f"t{f}", f"the sim {state}, {f} % of {'a window' if driver == 'free' else 'a run'} of {D:.1f} s ({el:.1f} s after the start); simState: {brief(s)}", s))
        tp = time.monotonic(); shot(f"t{f}", frames[-1][1])
        if paused: buttons(pg).nth(pb).click(); t0 += time.monotonic() - tp   # resume; the time of the capture does not count
    how = "moves by itself" if driver == "free" else f"started with button {driver + 1}" + (f", run capped at {CAP_S:.0f} s" if capped else "")
    return frames, f"{'/'.join(str(f) + ' %' for f in FRACTIONS)} of a {'window' if driver == 'free' else 'run'} of {D:.1f} s ({how}); t0 is the initial-state capture sim-<w>"
