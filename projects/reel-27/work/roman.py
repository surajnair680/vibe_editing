"""Rough Hinglish romanisation of Scribe's Devanagari words, for the timeline words track only (not captions)."""
import re
from indic_transliteration import sanscript as S
V = "aeiou"


def roman(w):
    if not re.search(r"[ऀ-ॿ]", w): return w
    r = S.transliterate(w, S.DEVANAGARI, S.ITRANS)
    r = r.replace("A", "aa").replace("I", "ee").replace("U", "oo").replace("~N", "n").replace("M", "n")
    r = r.replace(".N", "n").replace(".n", "n").replace("RRi", "ri").replace(".D", "d").replace(".d", "d").replace("|", ".").replace("sh", "sh").lower()
    r = re.sub(r"(?<=[^aeiou])a(?=[^aeiou][aeiou])", lambda m: "", r) if len(r) > 4 else r  # medial schwa
    if len(r) > 2 and r.endswith("a") and r[-2] not in V and not r.endswith("aa"): r = r[:-1]
    return r
