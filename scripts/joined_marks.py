"""What the layout and the italics of a joined book (join_book.py) say, as data beside the text, which stays as it is.

Each FIELD gets
  paragraphs  [{at, end}]: its paragraphs, if it has more than one
  lines       [at]: a line break that opens no paragraph: a line of verse, or, in a note, the next work of a list
  languages   [{at, end, lang, by}]: words not in the language of the field (French; Latin for `latin`):
              lang  grc, he, syr, ar: by the script; la: Latin
              by    "script"; "vulgate" (four words running are in the Vulgate); "words" (its words and spelling are
                    Latin and not French); "reader" (a page's language_decisions)
  unsure      [{at, end}]: words in italics that may be Latin; a reader has still to say (`join_book.py --review-latin`)

Latin is looked for in the italics of the French fields, sentence by sentence, and in the sentences of the notes, which the
print does not set in italics. A name or a single word that both languages have is left alone.
"""
import math
import re
import unicodedata
from collections import Counter
from functools import lru_cache

from bible_refs import BOOK, vulgate


def phrase(letters, more=""):
    """Words in one script, with what stands between them on a line."""
    return f"[{letters}][{letters}{more}]*(?:[ ,.·'’᾽-]+[{letters}][{letters}{more}]*)*"


SCRIPT = re.compile("(?P<grc>" + phrase("\u0370-\u03ff\u1f00-\u1fff", "\u0300-\u036f") + ")|(?P<he>" + phrase("\u0590-\u05ff\ufb1d-\ufb4f")
                    + ")|(?P<syr>" + phrase("\u0700-\u074f") + ")|(?P<ar>" + phrase("\u0600-\u06ff") + ")")
CALL = re.compile(r"\^\{[^}]*\}")
WORD = re.compile(r"[^\W\d_]+")
OTHER = "\u0370-\u03ff\u1f00-\u1fff\u0590-\u05ff\ufb1d-\ufb4f\u0600-\u074f"
SENTENCE = re.compile(r"(?:\^\{[^}]*\}|[^.;:?!()\[\]\n…" + OTHER + r"])+")
ITALIC = re.compile(r"_([^_]+)_")
# A citation, not a quotation: "Cornman, in Templo naturæ, page 289".
CITES = re.compile(r"\b(?:pages?|livres?|chapitres?|num[ée]ros?|versets?|[Vv]oyez|dans|sur|vers|selon|les?|la|des?|du|chez|articles?|lettres?|"
                   r"questions?|discours|tomes?|dissertations?)\b(?!\s+[a-z]*(?:is|orum|arum|ibus|o|æ)\b)|\bDe\s+[A-ZÀ-Ý]", re.I)
SURE, NOTE_SURE, LEAST, FEW = 1.6, 1.9, -1, 4          # the mean evidence for each word, in natural logarithms; words in a note's sentence


def bare(word):
    """vesperè, VESPERE, ejus: vespere, eius. Accents tell little: Calmet's Latin has them too."""
    w = unicodedata.normalize("NFD", word.lower().replace("æ", "ae").replace("œ", "oe").replace("ſ", "s"))
    return "".join(c for c in w if not unicodedata.combining(c)).replace("j", "i").replace("v", "u")


def words(text):
    return [bare(w) for w in WORD.findall(CALL.sub("", text))]


class Model:
    """How likely words are in one language: the word itself, and its groups of three letters for one never seen."""

    def __init__(self, texts):
        self.words, self.threes, self.small = Counter(), Counter(), Counter()
        for t in texts:
            self.small.update(bare(w) for w in WORD.findall(t) if w.islower())      # not a name: Asaph, Harim
            self.words.update(words(t))
        for w, n in self.words.items():
            for g in self.groups(w):
                self.threes[g] += min(n, 5)
        self.n, self.m = sum(self.words.values()), sum(self.threes.values())

    @staticmethod
    def groups(w):
        w = f"^{w}$"
        return [w[i:i + 3] for i in range(len(w) - 2)]

    def word(self, w):
        return math.log((self.words[w] + .1) / self.n)

    def letters(self, w):
        g = self.groups(w)
        return sum(math.log((self.threes[x] + .5) / self.m) for x in g) / max(1, len(g))


@lru_cache(None)
def latin():
    """(the model, every four words running) of the Vulgate."""
    texts = [t for name, (vul, *_) in BOOK.items() if name not in ("Siracide", "Néhémie") for t in vulgate(vul).values()]
    fours = set()
    for t in texts:
        w = words(t)
        fours.update(tuple(w[i:i + 4]) for i in range(len(w) - 3))
    return Model(texts), fours


class Reader:
    def __init__(self, french):
        """french: texts known to be French."""
        self.fr, (self.la, self.fours) = Model(french), latin()

    def evidence(self, ws):
        """Above 0: Latin; below: French. The mean for each word."""
        total = 0
        for w in ws:
            a, b = self.la.words[w], self.fr.words[w]
            seen = self.la.word(w) - self.fr.word(w) if a or b else 0
            total += max(-4, min(4, seen)) + max(-3, min(3, 1.5 * (self.la.letters(w) - self.fr.letters(w))))
        return total / len(ws)

    def judge(self, text):
        """ "vulgate" or "words": Latin; "": not Latin; None: cannot tell."""
        ws = words(text)
        if re.fullmatch(r"\W*[^\W\d_]+(?:-[^\W\d_]+)+\W*", text):      # Baal-Gad: a name, or Hebrew in our letters
            return ""
        if any(tuple(ws[i:i + 4]) in self.fours for i in range(len(ws) - 3)):
            return "vulgate"
        e = self.evidence(ws)
        if len(ws) == 1:
            w = WORD.search(CALL.sub("", text)).group()
            return "words" if (w.islower() and len(w) > 3 and "é" not in w and self.la.small[ws[0]] > 2 and not self.fr.words[ws[0]]) else ""
        return "words" if e > SURE else "" if e < LEAST else None

    def italics(self, text):
        """[(at, end, by)] for the Latin in italics; by None where a reader has to say."""
        out = []
        for m in ITALIC.finditer(text):
            parts = [(m.start(1) + s.start(), m.start(1) + s.end()) for s in SENTENCE.finditer(m[1]) if words(s[0])]
            out += self.runs(text, [(a, b, self.judge(text[a:b])) for a, b in parts])
        return out

    def runs(self, text, parts):
        """Neighbours of one judgement are one stretch. A word or two, or a doubt, goes with neighbours that agree."""
        judged = [j for *_, j in parts]
        for i, (a, b, j) in enumerate(parts):
            if j is None or len(words(text[a:b])) < 3 and j != "vulgate":
                near = {bool(x) for x in (next((judged[k] for k in range(i - 1, -1, -1) if judged[k] is not None), None),
                                          next((judged[k] for k in range(i + 1, len(judged)) if judged[k] is not None), None)) if x is not None}
                if len(near) == 1:
                    judged[i] = (judged[i] or "words") if near.pop() else ""
        out = []
        for (a, b, _), j in zip(parts, judged):
            if j == "":
                out.append(None)
            elif out and out[-1] and (out[-1][2] is None) == (j is None):
                out[-1] = (out[-1][0], b, j and ("vulgate" if "vulgate" in (j, out[-1][2]) else j))
            else:
                out.append((a, b, j))
        return [(a + len(text[a:b]) - len(text[a:b].lstrip(" ,_")) + len(re.match(r"[ ,_]*(ou )?", text[a:b])[1] or ""), a + len(text[a:b].rstrip(" ,_")), j) for a, b, j in filter(None, out)]

    def sentences(self, text):
        """The same for a note: whole sentences, of FEW words at least unless they stand between two."""
        parts = []
        for s in SENTENCE.finditer(text):
            ws = words(s[0])
            if not ws:
                continue
            j = "" if CITES.search(s[0]) else self.judge(s[0]) if len(ws) >= FEW else ""
            if j != "vulgate" and j != "":
                e = self.evidence(ws)
                j = "words" if e > NOTE_SURE else None if e > .8 else ""
            parts.append((s.start(), s.end(), j))
        return self.stretches(text, parts)

    def stretches(self, text, parts):
        for i in range(1, len(parts) - 1):
            a, b, j = parts[i]
            if j == "" and parts[i - 1][2] and parts[i + 1][2] and len(words(text[a:b])) < FEW and not CITES.search(text[a:b]):
                parts[i] = (a, b, "words")
        out = []
        for a, b, j in parts:
            if j == "":
                out.append(None)
            elif out and out[-1] and (out[-1][2] is None) == (j is None) and not re.search("[" + OTHER + "]", text[out[-1][1]:a]):
                out[-1] = (out[-1][0], b, j and ("vulgate" if "vulgate" in (j, out[-1][2]) else j))
            else:
                out.append((a, b, j))
        return [(a + len(text[a:b]) - len(text[a:b].lstrip(" ,_0123456789-")), a + len(text[a:b].rstrip(" ,_")), j) for a, b, j in filter(None, out)]


def layout(text, note=False):
    """(paragraphs, lines) of a text."""
    paragraphs, lines, start, italic = [], [], 0, False
    for i, c in enumerate(text):
        if c == "_":
            italic = not italic
        elif c == "\n":
            if note or italic or re.search(r"_[.,;:!?]*$", text[:i]) and text[i + 1:i + 2] == "_":
                lines.append(i)
            else:
                paragraphs.append({"at": start, "end": i})
                start = i + 1
    return paragraphs and paragraphs + [{"at": start, "end": len(text)}], lines


def marks(fields, notes, decisions=None):
    """Fill in every FIELD. fields: [(holder, name, FIELD)]; notes: the ids of the notes; decisions: {id of a FIELD:
    [{at, end, lang}]}, lang null for words that are in no other language."""
    fields, decisions = list(fields), decisions or {}
    french = [ITALIC.sub(" ", f["text"]) if name not in ("french", "translation") else f["text"].replace("_", "")
              for holder, name, f in fields if name != "latin" and holder not in notes]
    reader = Reader(french)
    for holder, name, f in fields:
        t, note = f["text"], holder in notes
        paragraphs, lines = layout(t, note)
        found = [{"at": m.start(), "end": m.end(), "lang": m.lastgroup, "by": "script"} for m in SCRIPT.finditer(t)]
        unsure, mine = [], decisions.get(id(f), [])
        if name != "latin":
            for a, b, by in reader.sentences(t) if note else reader.italics(t):
                if any(a < d["end"] and b > d["at"] for d in mine):
                    continue
                if by:
                    found.append({"at": a, "end": b, "lang": "la", "by": by})
                else:
                    unsure.append({"at": a, "end": b})
            found += [{"at": d["at"], "end": d["end"], "lang": d["lang"], "by": "reader"} for d in mine if d["lang"]]
        found.sort(key=lambda x: (x["at"], -x["end"]))
        f.update({k: v for k, v in (("paragraphs", paragraphs), ("lines", lines), ("languages", found), ("unsure", unsure)) if v})
