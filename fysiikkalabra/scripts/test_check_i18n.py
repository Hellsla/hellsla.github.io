"""Tests for the one-word strings of check_i18n.py and translate_kit.py. Run: python scripts/test_check_i18n.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_i18n as c, translate_kit as kit

passed = failed = 0
def check(name, ok, info=""):
    global passed, failed
    if ok: passed += 1
    else: failed += 1; print("FAIL", name, info)

def errs(a, b, s2=False):
    out = []; c.S2 = s2; c.same_data(a, b, "x", out); c.S2 = False; return out

FI = {"answer": "kalium", "options": [{"id": "a", "text": "kupari"}, {"id": "b", "text": "halogeenit"}], "label": "jakso"}
check("a one-word lowercase string left in Finnish is reported", len(errs(FI, FI)) == 4, errs(FI, FI))
EN = {"answer": "potassium", "options": [{"id": "a", "text": "copper"}, {"id": "b", "text": "halogens"}], "label": "period"}
check("translated words are fine", not errs(FI, EN), errs(FI, EN))
check("plain Finnish (S2) keeps its words", not errs(FI, FI, s2=True), errs(FI, FI, s2=True))
same = {"glossary": ["massa"], "predictions": ["pred-1", "ennuste-2"], "text": "neon", "title": "beta", "unit": "m"}
check("glossary terms, prediction ids, words spelled alike and symbol units are fine", not errs(same, same), errs(same, same))
found = [s for _, s in kit.walk({"activities": [{"id": "vesi", "predictions": ["pred-1"], "answer": "kalium", "options": ["kupari", "rauta"]}]}, c.TEXT_KEYS)]
check("translate_kit hands the translator the one-word strings, not the ids", found == ["kalium", "kupari", "rauta"], found)

found = [s for _, s in kit.walk({"tasks": [{"parts": [{"answer": [{"name": "bat", "unit": "kierrosta"}]}]}]}, c.TEXT_KEYS)]
check("a task's variable name is not a word to translate; a unit in words is", found == ["kierrosta"], found)

print(f"test_check_i18n: {passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
