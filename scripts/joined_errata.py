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
    ("05_deuteronome", 104, "un"): ("comme ", " paradis terrestre"),
    ("05_deuteronome", 155, "la montagne"): ("toujours sur ", " pendant"),
    ("05_deuteronome", 224, "pendant"): ("jours, ", " cette Fête"),
    ("05_deuteronome", 253, "les"): ("les Prêtres et ", " Lévites"),
    ("05_deuteronome", 300, "qui"): ("le mari ", " l'a quittée"),
    ("05_deuteronome", 306, "גבר"): ("ילבש ", " שמלת"),
    ("05_deuteronome", 329, "une"): ("contre ", " brebis"),
    ("05_deuteronome", 396, ":"): ("il leur dit ", " J'ai"),
    ("05_deuteronome", 397, "a"): ("le Seigneur ", " promise"),
    ("05_deuteronome", 401, "quam"): ("terram, ", " ei pollicitus"),
    ("05_deuteronome", 432, "à"): ("non seulement ", " ce qui arriva"),
    ("01_genese", 226, "ou"): ("", " lui ai-je"),
    ("01_genese", 259, "quatre cents"): ("la stade étant de ", ""),
    ("01_genese", 340, "nommé"): ("Fleuve ", " _Axiaces_"),
    ("01_genese", 362, "avec"): ("et ", " _Pharas_"),
    ("01_genese", 420, "7."): ("parle au verset ", ""),
    ("01_genese", 522, "la mer"): ("au-delà de ", " morte"),
    ("01_genese", 537, "Elles"): ("", " avaient pris"),
    ("01_genese", 544, "vous"): ("Je sais que ", " avez"),
    ("01_genese", 561, "ou"): ("verger ", " un bois"),
    ("01_genese", 686, "une"): ("signifie ", " espèce"),
    ("01_genese", 697, "_Ma"): ("", " justice m'écoutera"),
    ("01_genese", 724, "Iduméens"): ("Les ", " durant"),
    ("01_genese", 748, "la"): ("Il ", " prit"),
    ("01_genese", 749, "ou"): ("Tribus, ", " tout"),
    ("01_genese", 768, "plus"): ("un ", " grand nombre"),
    ("01_genese", 777, "les"): ("Voilà ", " fils"),
    ("01_genese", 919, "vitem"): ("_Deligans ad ", ""),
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
