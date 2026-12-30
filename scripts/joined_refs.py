"""The Bible references of a joined book (join_book.py) as data, beside the text, which stays as it is.

Each FIELD gets
  refs        [{at, end, book, chapter, verse, to, by}]: text[at:end] names that place. One entry for each verse or run
              of verses: "Genèse 1:16-17, 20" gives two. `book` is a key of books.json, in the Vulgate's division
              (1 Samuel = 1-kings, 1 Chroniques = 1-paralipomenon, Néhémie = 2-esdras), psalms and verses in the Vulgate's
              numbering, as Calmet has them. No `verse`: the whole chapter; `to`: the last verse of a run; `to_chapter`
              if that is in a later chapter; `following`: "et suivants".
              by: "name" (the text names the book) or "context" (it does not: "ci-dessus, chapitre 17:20",
              "verset 5"; the book, or the chapter, that the comment is on) or "reader" (a page's reference_decisions;
              `note` gives the reason, where the place meant is not the one the words give)
              Apocrypha outside the Vulgate text (3-esdras, 4-esdras, 3-machabees) are given as named, unchecked.
  unresolved  [{at, end, why}]: looks like a reference, and stays text. why:
              no_such_verse   not in the Vulgate
              which_book      Rois, Esdras, Machabées... without a number, or one there is not
              no_book         a chapter with no book, where another book or work is spoken of just before, or none is
              no_chapter      the same for a verse alone
              other_work      likely another work, e.g. Tertullian's Apologeticum
              count           a count of titles, not a chapter number
              no_place, other_edition, doubtful    only as a reader's decision
              A reader's decision has by: "reader" and its reason in `note`. What is left without one, and is neither
              other_work nor count, is still to be read.

Nothing is guessed: a place is given only when the Vulgate has it, and "context" only when no other book of the Bible
and no other chapter comes before in the paragraph (for a note, also just before its call), or there
is a direct indication such as "ici", a named chapter or a preface's chapter-by-chapter outline.
The parser is stricter than bible_refs.find_refs, which has to read the old print as well; the names, their
abbreviations and the Vulgate are bible_refs'.
"""
import re

from bible_refs import ABBR, BOOK, NUMBERED, Ref, exists, num, plain, resolve

ALIAS = dict(ABBR, esaie="Isaïe", sapient="Sagesse", hebraer="Hébreux")
ORDINAL = {"premier": 1, "second": 2, "deuxieme": 2, "troisieme": 3, "quatrieme": 4}
W = r"[A-Za-zÀ-ÿſæœÆŒ]"
_B = r"(?:Cantique_?\s+des\s+[Cc]antiques|[A-ZÀ-ÝÆŒ]" + W + r"{0,14}|psaumes?)"
NAME = (r"(?:(?P<n>[1-4]|I{1,3}|IV|[Pp]remier|[Ss]econd|[Dd]euxième|[Tt]roisième|[Qq]uatrième)\s*[.,]?\s*(?:[Ll]ivre\s+)?(?:des?\s+)?)?"
        r"(?P<b>" + _B + r")(?!" + W + r")")
CHAP = r"(?:[Cc]hapitres?|[Cc]hap\.|[Cc]h\.)"
VERS = r"(?:[Vv]ersets?|[Vv]ers\.|℣\.?)"
N = r"\d{1,3}(?!\d)"
ROM = r"(?:(?=[IVXLC])[IVXLC]+|(?=[ivxlc])[ivxlc]+)(?!" + W + r")"
# after the last number: not the start of something else ("40 ans", "3 Rois 5", "12:4", "1°")
STOP = r"(?!\s*:\s*\d|\s*\.?\s*(?:[Ll]ivre|(?:" + "|".join(["Rois", "Reg", "Paral", "Esdr", "Mach", "Cor", "Thess", "Tim", "Pierre", "Petr",
                                                           "Jean", "Joan", "Samuel", "Chron"]) + r")" + W + r"*)|°)"
END = r"(?=\s*(?:$|[.,;:!?)\]»_\u2014–-]|\^\{|et\b|&|" + VERS + r"))"
FIRST = re.compile(r"(?:_)?\s*[.,]?\s*(?:_)?\s*(?:(?:au|aux)\s+)?(?:" + CHAP + r"\s*)?(?P<c>" + N + r")(?:\s*:\s*|\s*[.,]?\s*" + VERS + r"\s*)(?P<v>" + N + r")")
FIRST_ROMAN = re.compile(r"\s*[.,]?\s*(?:" + CHAP + r"\s*)?(?P<c>" + ROM + r")\s*[.,:]\s*(?:" + VERS + r"\s*)?(?P<v>" + N + r")")
ALONE = re.compile(r"\s*[.,]?\s*(?:(?:au|aux)\s+)?(?P<w>" + CHAP + r"\s*)?(?P<c>" + N + r")" + STOP + END)
MORE_CV = re.compile(r"\s*[.,;]?\s*(?:(?:et|&)\s+)?(?:(?:au|aux)\s+)?(?:" + CHAP + r"\s*)?(?P<c>" + N + r")\s*:\s*(?P<v>" + N + r")")
RANGE = re.compile(r"\s*[-–]\s*(?:(?P<c>" + N + r")\s*:\s*)?(?P<v>" + N + r")" + STOP)
MORE_V = re.compile(r"\s*(?:,\s*(?:et\s+)?|\.\s*(?:et\s+)?|et\s+|&\s+)(?:" + VERS + r"\s*)?(?P<v>" + N + r")" + STOP + END)
FOLLOWING = re.compile(r"\s*,?\s*(?:et|&)\s+suiv(?:ante?s?\b|\.)")
OF_BOOK = re.compile(r"\s*[.,]?\s*(?:du\s+[Ll]ivre\s+)?(?:(?:de\s+)?(?:l['’]\s*|la\s+)(?:[ÉE]pître|[Ll]ettre)\s+(?:aux?|à)\s+|de\s+ces\s+|de\s+la\s+|de\s+l['’]\s*|du\s+|des\s+|de\s+|d['’]\s*)(?:[Ll]ivre\s+(?:de\s+(?:la\s+|l['’])?|des\s+|d['’]))?" + NAME)
NAMED = re.compile(r"(?<!" + W + r")(?<!\d)(?<!\d[.:])" + NAME)
BARE_CV = re.compile(r"(?<!" + W + r")" + CHAP + r"\s*(?P<c>" + N + "|" + ROM + r")(?:\s*:\s*|\s*[.,]?\s*(?:et\s+)?" + VERS + r"\s*)(?P<v>" + N + r")" + STOP)
BARE_C = re.compile(r"(?<!" + W + r")" + CHAP + r"\s*(?P<c>" + N + r")" + STOP + r"(?!\s*" + W + r"*\s*:\s*\d)")
BARE_V = re.compile(r"(?<!" + W + r")" + VERS + r"\s*(?P<v>" + N + r")" + STOP)
OF_CHAPTER = re.compile(r"\s*[.,]?\s*(?:du|de\s+ce)\s+(?:même\s+)?" + CHAP + r"(?:\s*(?P<c>" + N + r")" + STOP + r")?")
# "versets 10 et 22 du Chapitre 8", "verset 5 du chapitre suivant", "au chapitre suivant, verset 5"
VERSES_OF = re.compile(r"(?<!" + W + r")" + VERS + r"\s*(?P<vs>" + N + r"(?:(?:\s*[.,]\s*|\s+(?:et|&)\s+)+" + N + r")*)[\s.,]*du\s+(?:même\s+)?"
                       r"(?:" + CHAP + r"\s*(?:(?P<c>" + N + r")" + STOP + r"|(?P<rel>précédent|suivant)\b)|[Pp]saume\s+(?P<p>" + N + r"))")
RELATIVE = re.compile(r"(?<!" + W + r")" + CHAP + r"\s+(?P<rel>précédent|suivant)[\s.,]*(?:au\s+)?" + VERS + r"\s*(?P<v>" + N + r")" + STOP)
ELSEWHERE = re.compile(r"\b(?:[Ii]nfra|[Ss]upra|[Cc]i-(?:dessus|dessous|devant|après))[\s,.]*(?P<c>" + N + r")\s*:\s*(?P<v>" + N + r")")
OUTSIDE = {("Esdras", 3): "3-esdras", ("Esdras", 4): "4-esdras", ("Machabées", 3): "3-machabees", ("Machabées", 4): "4-machabees"}
THIS_BOOK = re.compile(r"(?:[Cc]i-(?:dessus|devant|après|dessous)|[Pp]lus\s+(?:haut|bas))[^.;]{0,25}$")
THIS_BOOK_AFTER = re.compile(r"[\s.,]*(?:de\s+ce\s+(?:même\s+)?[Ll]ivre|ci-(?:dessus|devant|après|dessous))")
OTHER_WORK = re.compile(r"\b(?:[Ll]ivres?|[Qq]uestions?|[Hh]omélies?|[Ss]ermons?|[Tt]raités?|[Dd]iscours|[Ll]ettres?|[Éé]pîtres?|[Cc]ité|"
                        r"[Hh]istoires?|[Tt]omes?|[Pp]ages?|[Pp]artie|[Cc]anons?|[Tt]itres?|[Cc]ommentaires?)\b")
EPISTLE = re.compile(r"\b(première|seconde|deuxième|troisième)\s+(?:épître\s+)?(?:à|aux|de)\s+(?:saint\s+)?$", re.I)
LOCAL_VERSE = re.compile(r"\b(?:ici|ce chapitre|voyez(?: aussi)?(?: ci-après)?)\s*[,.:]?\s*(?:(?:au|le|les|aux)\s+)?$", re.I)
CHAPTER_NOTE = re.compile(r"Chapitres? \d+(?:(?:, | et )\d+)*\.")
OTHER_TAGS = {"classical", "commentators", "rabbis", "fathers", "title"}
PEOPLE = {"judith", "esther", "job", "daniel", "ruth", "josue", "tobie", "samuel", "marc", "luc", "jean", "pierre", "jacques"}


def book_of(m):
    """(books.json key, or None; is the name one of the Bible's?) for a NAME match."""
    word = plain(re.sub(r"\s+", " ", m.group("b").replace("_", "")))
    name = "Cantique des cantiques" if word.startswith("cantique des") else ALIAS.get(word)
    if not name:
        return None, False
    n = m.group("n")
    n = None if n is None else ORDINAL.get(plain(n)) or num(n)
    book = resolve(name, n)
    if book is None and n is not None and name not in NUMBERED:
        book = resolve(name, None)                  # "verset 2. Genèse 3:4": the number is not the name's
        n = None
    return (BOOK[book][0] if book else OUTSIDE.get((name, n))), True


def there(book, chapter, verse=None):
    """Does the Vulgate have the place? A book it does not have cannot be checked."""
    if book in OUTSIDE.values():
        return True
    name = next(k for k, v in BOOK.items() if v[0] == book)
    return bool(exists(Ref(0, 0, name, None, chapter, [verse] if verse is not None else [], "")))


class Reader:
    """The references of one text."""

    def __init__(self, text, book=None, chapter=None, lead="", outline=None, decisions=()):
        """For a note, lead is the text before its call. The outline range covers a preface's chapter list."""
        self.outline, self.decisions = outline or range(0), decisions
        self.t, self.book, self.chapter, self.lead = text, book, chapter, lead
        self.refs, self.unresolved, self.taken = [], [], []

    def free(self, a, b):
        return all(b <= x or a >= y for x, y in self.taken)

    def put(self, at, end, book, chapter, verse, by, to=None, to_chapter=None):
        self.taken.append((at, end))
        ok = there(book, chapter, verse)
        if ok and to is not None:
            ok = there(book, to_chapter or chapter, to) and (bool(to_chapter and to_chapter > chapter) or (to_chapter or chapter) == chapter and to > verse)
        if not ok:
            self.unresolved.append({"at": at, "end": end, "why": "no_such_verse"})
            return False
        r = {"at": at, "end": end, "book": book, "chapter": chapter}
        r.update({k: v for k, v in (("verse", verse), ("to", to), ("to_chapter", to_chapter)) if v is not None})
        self.refs.append(dict(r, by=by))
        return True

    def leave(self, at, end, why):
        self.taken.append((at, end))
        self.unresolved.append({"at": at, "end": end, "why": why})

    def verses(self, at, pos, book, chapter, verse, by):
        """The verse read up to `pos`, then what follows it: a run, more verses, more chapters of the book."""
        while True:
            m = RANGE.match(self.t, pos)
            to, to_chapter = None, None
            if m:
                to, to_chapter = int(m.group("v")), m.group("c") and int(m.group("c"))
                pos = m.end()
            ok = self.put(at, pos, book, chapter, verse, by, to, to_chapter)
            last = to or verse
            chapter = to_chapter or chapter
            f = FOLLOWING.match(self.t, pos)
            if f and ok:
                self.refs[-1].update(end=f.end(), following=True)
                pos = f.end()
                self.taken[-1] = (at, pos)
            m = MORE_CV.match(self.t, pos)
            if m and self.free(m.start("c"), m.end()):
                at, pos, chapter, verse = m.start("c"), m.end(), int(m.group("c")), int(m.group("v"))
                continue
            m = MORE_V.match(self.t, pos)
            if m and self.free(m.start("v"), m.end()) and int(m.group("v")) > last and there(book, chapter, int(m.group("v"))):
                at, pos, verse = m.start("v"), m.end(), int(m.group("v"))
                continue
            return pos

    def chapters(self, at, pos, book, chapter, by):
        """Whole chapters: "Exode 25, 26 et 27"."""
        if not self.put(at, pos, book, chapter, None, by):
            return
        while True:
            m = MORE_CV.match(self.t, pos)
            if m and self.free(m.start("c"), m.end()):
                self.verses(m.start("c"), m.end(), book, int(m.group("c")), int(m.group("v")), by)
                return
            m = RANGE.match(self.t, pos) or MORE_V.match(self.t, pos)
            if not m or not self.free(m.start("v"), m.end()) or m.groupdict().get("c") or int(m.group("v")) <= chapter or not there(book, int(m.group("v"))):
                return
            if m.re is RANGE:                       # chapters 3-5: one entry each would claim words that are not there
                self.refs[-1].update(end=m.end(), to_chapter=int(m.group("v")))
                self.taken[-1] = (self.refs[-1]["at"], m.end())
            else:
                self.put(m.start("v"), m.end(), book, int(m.group("v")), None, by)
            chapter, pos = int(m.group("v")), m.end()

    def sentence_before(self, at, stop=r"[\n]"):
        """The paragraph up to `at`."""
        return re.split(stop, self.t[:at])[-1]

    def others_named(self, text, but=None):
        """Is a book of the Bible other than `but` named in `text`?"""
        for m in NAMED.finditer(text):
            book, known = book_of(m)
            if known and (book is None or book != but):
                return True
        return False

    def named(self):
        for m in NAMED.finditer(self.t):
            book, known = book_of(m)
            if not known or not self.free(m.start("b"), m.end()):
                continue
            at = m.start() if m.group("n") and ALIAS.get(plain(m.group("b"))) in NUMBERED else m.start("b")
            if book is None and not m.group("n"):
                epistle = EPISTLE.search(self.t[:at])
                name = ALIAS.get(plain(m.group("b")))
                if epistle and name in {"Pierre", "Corinthiens", "Timothée", "Thessaloniciens"}:
                    n = {"première": 1, "seconde": 2, "deuxième": 2, "troisième": 3}[epistle[1].lower()]
                    title = resolve(name, n)
                    if title:
                        at, book = epistle.start(), BOOK[title][0]
            k = FIRST.match(self.t, m.end()) or FIRST_ROMAN.match(self.t, m.end())
            if k and "\n" in k.group():                 # "des Hébreux.\n1. Moïse...": a numbered paragraph
                k = None
            if k and not self.free(at, k.end()):
                continue
            if k:
                if book is None:
                    self.leave(at, k.end(), "which_book")
                else:
                    self.verses(at, k.end(), book, num(k.group("c")), int(k.group("v")), "name")
                continue
            k = ALONE.match(self.t, m.end())
            if k and "\n" not in k.group() and self.free(at, k.end()) and not (plain(m.group("b")) in PEOPLE and "," in self.t[m.end():k.start("c")] and not k.group("w")):
                if re.match(r"\.\s+titres\b", self.t[k.end():]):
                    self.leave(at, k.end(), "count")
                elif book is None:
                    self.leave(at, k.end(), "which_book")
                elif re.search(r"\blivre des $", self.t[:at], re.I) and not m.group("n"):
                    self.chapters(at, k.end(), book, int(k.group("c")), "name")
                elif OTHER_WORK.search(re.split(r"[;\n]|(?<=\d)\. ", self.t[:at])[-1][-90:]) and not k.group("w"):
                    self.leave(at, k.end(), "other_work")
                else:
                    self.chapters(at, k.end(), book, int(k.group("c")), "name")

    def of_book(self, pos):
        """ "... du chapitre 3 de la Genèse": (the book, where the name ends), or None."""
        m = OF_BOOK.match(self.t, pos)
        if m:
            book, known = book_of(m)
            if known:
                return book, m.end()
        return None

    def bare(self):
        """Chapters and verses with no book before them."""
        for m in ELSEWHERE.finditer(self.t):
            if self.book and self.free(m.start("c"), m.end()):
                self.verses(m.start("c"), m.end(), self.book, int(m.group("c")), int(m.group("v")), "context")
        for m in RELATIVE.finditer(self.t):
            if self.free(m.start(), m.end()):
                chapter = self.neighbour(m.start(), m.group("rel"))
                if chapter:
                    self.verses(m.start(), m.end(), self.book, chapter, int(m.group("v")), "context")
                else:
                    self.leave(m.start(), m.end(), "no_chapter")
        for m in VERSES_OF.finditer(self.t):
            if self.free(m.start(), m.end()):
                self.listed(m)
        for m in BARE_CV.finditer(self.t):
            if not self.free(m.start(), m.end()):
                continue
            c, v = num(m.group("c")), int(m.group("v"))
            span = RANGE.match(self.t, m.end())
            by = self.of_book(span.end() if span else m.end())
            if by:
                if not by[0] or not self.free(m.start(), by[1]):
                    self.leave(m.start(), m.end(), "which_book")
                else:
                    self.put(m.start(), by[1], by[0], c, v, "name",
                             int(span.group("v")) if span else None,
                             int(span.group("c")) if span and span.group("c") else None)
            elif self.own_book(m.start(), m.end()):
                self.verses(m.start(), m.end(), self.book, c, v, "context")
            else:
                self.leave(m.start(), m.end(), "no_book")
        # "Chapitre 9 de la Genèse, verset 4" names a single place.
        for m in BARE_C.finditer(self.t):
            if not self.free(m.start(), m.end()):
                continue
            by = self.of_book(m.end())
            if not by or not by[0]:
                continue
            v = re.match(r"[\s.,]*" + VERS + r"\s*(" + N + r")", self.t[by[1]:])
            if v and self.free(m.start(), by[1] + v.end()):
                self.verses(m.start(), by[1] + v.end(), by[0], int(m.group("c")), int(v[1]), "name")
        for m in BARE_V.finditer(self.t):
            if not self.free(m.start(), m.end()):
                continue
            v, k = int(m.group("v")), OF_CHAPTER.match(self.t, m.end())
            if k and k.group("c"):                  # verset 5 du chapitre 3 [de la Genèse]
                by = self.of_book(k.end())
                if by and (not by[0] or not self.free(m.start(), by[1])):
                    self.leave(m.start(), k.end(), "which_book")
                elif by:
                    self.put(m.start(), by[1], by[0], int(k.group("c")), v, "name")
                elif self.own_book(m.start(), k.end()):
                    self.put(m.start(), k.end(), self.book, int(k.group("c")), v, "context")
                else:
                    self.leave(m.start(), k.end(), "no_book")
            elif self.own_chapter(m.start(), m.end()):
                self.verses(m.start(), m.end(), self.book, self.chapter, v, "context")
            else:
                self.leave(m.start(), m.end(), "no_chapter")
        for m in BARE_C.finditer(self.t):
            if not self.free(m.start(), m.end()):
                continue
            by = self.of_book(m.end())
            if by and not by[0]:
                self.leave(m.start(), by[1], "which_book")
            elif by and self.free(m.start(), by[1]):
                self.put(m.start(), by[1], by[0], int(m.group("c")), None, "name")
            elif (self.book and m.start() in self.outline) or self.says_this_book(m.start(), m.end()):
                self.chapters(m.start(), m.end(), self.book, int(m.group("c")), "context")
            elif not OTHER_WORK.search(self.sentence_before(m.start())[-60:]):
                self.leave(m.start(), m.end(), "no_book")

    def neighbour(self, at, which):
        """The chapter before or after the comment's own, if nothing else is spoken of before."""
        before = self.lead + " " + self.sentence_before(at)
        if (not self.book or not self.chapter or self.others_named(before) or re.search(CHAP + r"\s*\d|\d:\d", before)
                or OTHER_WORK.search(before[-60:])):
            return None
        return self.chapter + (1 if which == "suivant" else -1)

    def listed(self, m):
        """VERSES_OF: each verse is an entry; the last has the words that name the chapter."""
        end, by, book, why = m.end(), "context", self.book, "no_book"
        if m.group("p"):
            book, chapter, by = "psalms", int(m.group("p")), "name"
        elif m.group("c"):
            chapter, named = int(m.group("c")), self.of_book(m.end())
            if named:
                (book, end), by, why = named, "name", "which_book"
            elif not self.own_book(m.start(), m.end()):
                book = None
        else:
            chapter, why = self.neighbour(m.start(), m.group("rel")), "no_chapter"
        if not book or not chapter or not self.free(m.start(), end):
            self.leave(m.start(), m.end(), why)
            return
        spans = [(m.start("vs") + n.start(), m.start("vs") + n.end(), int(n[0])) for n in re.finditer(r"\d+", m.group("vs"))]
        for i, (a, b, verse) in enumerate(spans):
            self.put(a if i else m.start(), end if i == len(spans) - 1 else b, book, chapter, verse, by)

    def decided(self):
        """What a reader has settled comes first; the lists that follow it are read from there."""
        self.taken += [(d["at"], d["end"]) for d in self.decisions]
        for d in self.decisions:
            n, note = len(self.refs), {"note": d["why"]} if d.get("why") else {}
            if "aside" in d:
                self.unresolved.append({"at": d["at"], "end": d["end"], "why": d["aside"], "by": "reader", **note})
                continue
            if not there(d["book"], d["chapter"], d.get("verse")):
                raise ValueError(f"a reference decision names no place: {d}")
            if d.get("verse"):
                self.verses(d["at"], d["end"], d["book"], d["chapter"], d["verse"], "reader")
            else:
                self.chapters(d["at"], d["end"], d["book"], d["chapter"], "reader")
            self.refs[n].update(note)

    def says_this_book(self, at, end):
        before = self.t[:at]
        return bool(self.book and (THIS_BOOK.search(before) or THIS_BOOK_AFTER.match(self.t, end))
                    and not OTHER_WORK.search(before[-30:]) and not self.others_named(before[-60:], self.book))

    def own_book(self, at, end):
        if not self.book or (self.outline and at not in self.outline):
            return False
        if self.says_this_book(at, end):
            return True
        return not self.others_named(self.lead + " " + self.sentence_before(at), self.book) \
            and not OTHER_WORK.search(self.sentence_before(at)[-60:])

    def own_chapter(self, at, end):
        if re.match(r"[\s.,]*(?:du\s+|au\s+)?" + CHAP + r"|\s+(?:de|des|du)\s+[A-ZÉ]", self.t[end:]):
            return False
        if not self.book or not self.chapter:
            return False
        before = self.lead + " " + self.sentence_before(at)
        local = LOCAL_VERSE.search(self.sentence_before(at))
        if local and not self.others_named(before[-len(local[0]) - 40:], self.book):
            return True
        if re.match(r"[\s.,]*(?:de\s+ce\s+(?:même\s+)?[Cc]hapitre)", self.t[end:]):
            return True
        return not self.others_named(before) and not re.search(CHAP + r"|\d:\d", before) and not OTHER_WORK.search(before[-60:])

    def read(self):
        self.decided()
        for m in VERSES_OF.finditer(self.t):            # before the psalm is read by itself
            if m.group("p") and self.free(m.start(), m.end()):
                self.listed(m)
        self.named()
        self.bare()
        for m in re.finditer(r"\b\d+:\d+\b", self.t):
            if self.free(m.start(), m.end()):
                self.leave(m.start(), m.end(), "no_book")
        key = lambda r: r["at"]
        return sorted(self.refs, key=key), sorted(self.unresolved, key=key)


def outlines(book):
    """Recognize the sequence of chapter summaries in a book's preface.

    Only notes giving chapter numbers alone, ascending from 1 to the book's
    last chapter. Restrict prose references to the span between those calls.
    """
    notes = {n["id"]: n["body"]["text"] for n in book["notes"]}
    limits = {}
    for part in book["intro"]:
        if "preface" not in part["folder"]:
            continue
        sequence = []
        for call in (part.get("body") or {}).get("calls", []):
            text = notes.get(call["note"], "")
            if CHAPTER_NOTE.fullmatch(text):
                sequence.append((call, [int(n) for n in re.findall(r"\d+", text)]))
        chapters = [n for _, nums in sequence for n in nums]
        if (len(sequence) < 5 or chapters != sorted(set(chapters)) or chapters[0] != 1
                or chapters[-1] != len(book["chapters"])):
            continue
        for call, _ in sequence:
            limits[call["note"]] = range(len(notes[call["note"]]))
        limits[part["id"]] = range(sequence[0][0]["at"], sequence[-1][0]["at"])
    return limits


def references(book, key, decisions=None):
    """Fill in the refs and unresolved of every FIELD of a joined book. decisions: {id of a FIELD: [decision]}."""
    decisions = decisions or {}
    from join_book import fields
    calls, place = {}, {}
    limits = outlines(book)
    tags = {n["id"]: set(n.get("tags", [])) for n in book["notes"]}
    for c in book["chapters"]:
        for x in [c] + c["verses"] + c["comments"]:
            place[x["id"]] = c["chapter"]
    for holder, name, f in fields(book):
        for c in f.get("calls", []):
            calls.setdefault(c["note"], (holder, f["text"][:c["at"]]))
    for holder, name, f in fields(book):
        if name == "latin":
            continue
        chapter, lead = place.get(holder), ""
        if holder in calls:                         # a note: on what its call is on
            by, before = calls[holder]
            chapter, lead = place.get(by), re.split(r"\n", before)[-1][-200:]
        limit = limits.get(holder)
        refs, left = Reader(f["text"], key if chapter or limit else None, chapter, lead, limit,
                            decisions.get(id(f), ())).read()
        # A note about a named work can contain chapter and line numbers too.
        # Keep these candidates available to a reader, separate from doubtful Bible links.
        kinds = tags.get(holder, set())
        if kinds & OTHER_TAGS and "verse" not in kinds:
            for r in left:
                wording = f["text"][r["at"]:r["end"]]
                if ("by" not in r and r["why"] in ("no_book", "no_chapter", "no_such_verse")
                        and re.match(CHAP + "|" + VERS, wording)
                        and not re.search(r"(?i)\b(?:voyez|suivant|précédent|même endroit|psaume|épître)\b",
                                          f["text"][max(0, r["at"]-25):r["end"]+20])):
                    r["why"] = "other_work"
        if refs:
            f["refs"] = refs
        if left:
            f["unresolved"] = left
