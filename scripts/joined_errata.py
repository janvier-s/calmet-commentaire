"""Locate corrections in the joined text, within the original page and field only."""
import re

from paths import DATA, load

# When the same word occurs twice, require the context in the correction's explanation
# or on the scan (Judith 41, the second name, and 97, the bottom of the first column).
CONTEXT = {
    ("02_exode", 64, "ils"): ("Vulgate, ", " sont"),
    ("02_exode", 132, "une"): ("qu'il y a ", " sorte"),
    ("02_exode", 142, "cet"): ("de ", " insecte"),
    ("02_exode", 172, "que"): ("Ménochius croit ", " ni"),
    ("02_exode", 208, "Gergesæi_,"): ("Pheresæi et ", " avant"),
    ("02_exode", 213, "une"): ("échangerez contre ", " brebis"),
    ("02_exode", 274, "ils"): ("chariots ; ", " se vantaient"),
    ("02_exode", 392, "levé"): ("la recherche du pain ", ""),
    ("02_exode", 413, "_schesch_"): ("sur le sujet du ", ""),
    ("02_exode", 485, "au"): ("mettre ", " bas"),
    ("02_exode", 487, "_Thummim_"): ("la racine de ", ""),
    ("02_exode", 600, "quatre"): ("en fonte ", " anneaux"),
    ("03_levitique", 112, "priez"): ("", " pour lui"),
    ("03_levitique", 241, "se"): ("pour ", " venger"),
    ("03_levitique", 282, "ils"): ("et ", " ne mourront"),
    ("03_levitique", 339, "_chamanim_"): ("les ", " étaient"),
    ("18_judith", 41, "_Jadason_"): ("aussi que ", " est mis"),
    ("18_judith", 97, "de"): ("la mort ", " Samuel"),
    ("04_nombres", 119, "ils"): ("", " ne laissaient pas"),
    ("04_nombres", 236, "dix-neuf"): ("y passa ", " ans"),
    ("04_nombres", 247, "Éléazar,"): ("et à ", ""),
    ("04_nombres", 261, "Zared_,"): ("torrent de ", ""),
    ("04_nombres", 297, "celle"): (": ", " du poisson"),
    ("04_nombres", 300, "תם"): ("tum, ", " pur"),
    ("04_nombres", 346, "premier"): ("Quant au ", " point"),
    ("04_nombres", 403, "et"): ("Philistins ", " l'Égypte"),
    ("04_nombres", 411, "mille"): ("au-delà des ", " coudées"),
}


def place(sources, volume, entry):
    """Add an erratum to its FIELD. Return the reason if it cannot be placed."""
    page, text = entry["page"], entry["text"]
    source = sources.get((volume, page, entry["field"]))
    if not source or not text:
        return "missing field or reading"
    field, start, end = source
    before, after = CONTEXT.get((volume, page, text), ("", ""))
    hits = list(re.finditer(re.escape(before + text + after), field["text"][start:end]))
    if len(hits) != 1:
        return f"{len(hits)} matches"
    at = start + hits[0].start() + len(before)
    stop = at + len(text)
    if any(at < e["end"] and stop > e["at"] for e in field.get("errata", [])):
        return "overlap"
    field.setdefault("errata", []).append(dict(entry, at=at, end=stop, volume=volume))
    return None


def corrections(book, sources):
    book["unplaced"] = []
    for vol in book["volumes"]:
        path = DATA / vol / "errata.json"
        for e in load(path) if path.exists() else []:
            reason = place(sources, vol, e)
            if reason:
                book["unplaced"].append(dict(e, volume=vol, reason=reason))
