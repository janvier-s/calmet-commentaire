#!/usr/bin/env python3
"""Report proper-noun spelling variants across a book's French text.

    CALMET_BOOK=18_judith python3 close_book/names.py

Read-only. Groups capitalized words (>= 5 letters) from commentary, French verses and
footnotes that share a loose phonetic/accent key (accents stripped, ph->f, trailing s/e
stripped) and shows every group with more than one spelling.
"""
import collections
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import book  # noqa: E402

SKIP = {
    "Chapitre", "Chapitres", "Verset", "Versets", "Livre", "Livres",
    "Commentaire", "Lettre", "Lettres", "Seigneur", "Dieux", "Grand",
    "Grande", "Grands", "Grandes", "Saint", "Sainte", "Saints", "Saintes",
    "Premiere", "Premier", "Premiers", "Seconde", "Second", "Seconds",
    "Ancien", "Ancienne", "Anciens", "Anciennes", "Nouveau", "Nouvelle",
    "Voyez", "Comme", "Après", "Apres", "Alors", "Ainsi", "Autres", "Autre",
    "Cette", "Celui", "Celle", "Celles", "Leurs", "Notre", "Votre",
    "Écriture", "Ecriture", "Histoire", "Version", "Versions", "Exemple",
    "Exemples", "Prophète", "Prophete", "Prophètes", "Prophetes",
    "Prêtre", "Pretre", "Prêtres", "Pretres", "Prince", "Princes",
    "Peuple", "Peuples", "Nation", "Nations", "Ville", "Villes",
    "Guerre", "Guerres", "Armée", "Armee", "Armées", "Armees",
    "Femme", "Femmes", "Homme", "Hommes", "Enfant", "Enfants",
    "Même", "Mêmes", "Meme", "Memes", "Dans", "Tous", "Toutes",
    "Toutes", "Quatre", "Cinq", "Sept", "Huit", "Douze", "Trente",
    "Parce", "Pendant", "Depuis", "Avant", "Entre", "Contre", "Selon",
    "Plusieurs", "Quelques", "Aucun", "Aucune", "Encore", "Enfin",
    "Cependant", "Toutefois", "Néanmoins", "Neanmoins", "Puisque",
    "Lorsque", "Quand", "Toute", "Faire", "Avoir", "Étant", "Etant",
    "Mais", "Pour", "Sans", "Sous", "Avec", "Chez", "Vers", "Voici",
    "Voilà", "Voila", "Lequel", "Laquelle", "Lesquels", "Lesquelles",
    "Commentateurs", "Commentateur", "Exemplaire", "Exemplaires",
    "Manuscrite", "Manuscrit", "Manuscrits", "Édition", "Edition",
    "Éditions", "Editions", "Capitale", "Capitales", "Province", "Provinces",
    "Montagne", "Montagnes", "Rivière", "Riviere", "Fleuve", "Fleuves",
    "Temple", "Temples", "Autel", "Autels", "Tente", "Tentes",
    "Général", "General", "Généraux", "Generaux", "Souverain", "Souverains",
    "Traducteur", "Traducteurs", "Interprète", "Interprete",
    "Interprètes", "Interpretes", "Auteur", "Auteurs", "Copiste", "Copistes",
    "Ancienne", "Moderne", "Modernes",
}


def key(word):
    s = unicodedata.normalize("NFD", word.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("æ", "ae").replace("œ", "oe").replace("ph", "f").replace("th", "t").replace("y", "i")
    s = re.sub(r"(.)\1+", r"\1", s)
    return re.sub(r"[es]+$", "", s)


def main():
    counts = collections.defaultdict(lambda: collections.defaultdict(set))
    occ = collections.Counter()
    # Skip words inside _italic_ Latin quotations only? Keep simple: check French fields, drop ALLCAPS.
    for p in sorted(book.PAGES):
        d = book.page(p)
        texts = []
        for c in d.get("commentary", []):
            for field in ("french_commentary", "french_translation"):
                if c.get(field):
                    texts.append(c[field])
        for v in d.get("verses", []):
            if v.get("french"):
                texts.append(v["french"])
        for f in d.get("footnotes", []):
            if f.get("text"):
                texts.append(f["text"])
        for t in texts:
            t = re.sub(r"\^\{\([a-z0-9]+\)\}", "", t)
            for m in re.finditer(r"(?<![A-Za-zÀ-ÿ])([A-ZÀ-Ý][a-zà-ÿœæ]{4,})(?![A-Za-zÀ-ÿ])", t):
                w = m.group(1)
                if w in SKIP:
                    continue
                k = key(w)
                if len(k) < 4:
                    continue
                occ[(k, w)] += 1
                counts[k][w].add(p)

    groups = []
    for k, forms in counts.items():
        if len(forms) < 2:
            continue
        # Ignore pure singular/plural or common verb/adjective pairs ending in s/e when both look French
        names = sorted(forms.keys(), key=lambda w: (-occ[(k, w)], w))
        total = sum(occ[(k, w)] for w in names)
        groups.append((total, k, names, forms))

    groups.sort(key=lambda x: (-x[0], x[1]))
    print(f"{book.VOL}: {len(groups)} spelling variant groups")
    for total, k, names, forms in groups:
        parts = []
        for w in names:
            ps = sorted(forms[w])
            shown = ",".join(str(x) for x in ps[:8]) + ("..." if len(ps) > 8 else "")
            parts.append(f"{w} ({occ[(k, w)]}; p{shown})")
        print(f"  {k}: " + " | ".join(parts))


if __name__ == "__main__":
    main()
