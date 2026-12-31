"""Check the page files of a book against their schema (schema/page.schema.json, schema/intro.schema.json).

  python3 check_pages.py <volume|book|all> ... [--all]    --all: every problem, not only an example of each

Reads only. Exit 1 if a page has a problem; `migrate_pages.py` fixes the ones that need no reader.
The schemas are standard JSON Schema; `validate` below knows the part of it they use, so nothing has to be
installed (it refuses a schema that uses more). Beyond the schemas: the comments of a page are numbered 1, 2, 3...,
and no footnote marker comes twice on a page.

An erratum (errata.json) whose corrected words are no longer on its page is a problem too: a later pass
put the printer's fault back. Verses that two pages both give in full, and long phrases doubled in a
comment, are only listed: look at the scan.
"""
import json
import re
import sys
from difflib import SequenceMatcher
from collections import defaultdict
from functools import lru_cache

from paths import DATA, SCRIPTS, pages, volumes_of

SCHEMAS = SCRIPTS / "schema"
KNOWN = {"$schema", "$defs", "$ref", "title", "description", "type", "required", "properties", "additionalProperties",
         "items", "anyOf", "enum", "pattern", "minimum"}
TYPES = {"object": dict, "array": list, "string": str, "integer": int, "null": type(None)}


@lru_cache(None)
def schema(name):
    return json.loads((SCHEMAS / f"{name}.schema.json").read_text(encoding="utf-8"))


def is_type(value, name):
    return isinstance(value, TYPES[name]) and not (name == "integer" and isinstance(value, bool))


def validate(value, sch, root, where=""):
    """[(where, message)] for `value` against the JSON Schema `sch`."""
    unknown = set(sch) - KNOWN
    if unknown:
        raise ValueError(f"check_pages.validate does not know {sorted(unknown)}")
    out = []
    if "$ref" in sch:
        out += validate(value, root["$defs"][sch["$ref"].removeprefix("#/$defs/")], root, where)
    if "type" in sch:
        names = [sch["type"]] if isinstance(sch["type"], str) else sch["type"]
        if not any(is_type(value, n) for n in names):
            return out + [(where, f"is {json.dumps(value, ensure_ascii=False)[:40]}, not {' or '.join(names)}")]
    if "enum" in sch and value not in sch["enum"]:
        out.append((where, f"unknown value {value!r}"))
    if isinstance(value, str) and "pattern" in sch and not re.search(sch["pattern"], value):
        out.append((where, "is empty" if not value.strip() else f"has a form not allowed: {value[:40]!r}"))
    if is_type(value, "integer") and "minimum" in sch and value < sch["minimum"]:
        out.append((where, f"is below {sch['minimum']}"))
    if isinstance(value, dict):
        props = sch.get("properties", {})
        out += [(where, f"lacks {k}") for k in sch.get("required", ()) if k not in value]
        for k, v in value.items():
            if k in props:
                out += validate(v, props[k], root, f"{where}.{k}".lstrip("."))
            elif sch.get("additionalProperties") is False:
                out.append((where, f"unknown key {k}"))
    if isinstance(value, list) and "items" in sch:
        for i, v in enumerate(value):
            out += validate(v, sch["items"], root, f"{where}[{i}]")
    if "anyOf" in sch:
        tries = [validate(value, s, root, where) for s in sch["anyOf"]]
        if all(tries):
            out += min(reversed(tries), key=len)  # of equals the last: the schemas put null first
    return out


def intro_pages(volume):
    return sorted((DATA / volume / "intro").glob("*/page_[0-9][0-9][0-9][0-9].json"))


def problems(page, kind="page"):
    """[(where, message)] for one parsed page; `kind` is "page" or "intro"."""
    out = validate(page, schema(kind), schema(kind))
    if out:
        return out
    ids = [c["commentary_id"] for c in page.get("commentary", [])]
    if ids != list(range(1, len(ids) + 1)):
        out.append(("commentary", f"commentary_id not 1, 2, 3...: {ids}"))
    seen = set()
    for i, f in enumerate(page.get("footnotes", [])):
        if f["marker"] in seen:
            out.append((f"footnotes[{i}].marker", f"twice on the page: {f['marker']}"))
        seen.add(f["marker"])
        if "editorial_commentary_id" in f and f["editorial_commentary_id"] not in ids:
            out.append((f"footnotes[{i}].editorial_commentary_id", "no such comment on this page"))
    return out


def check(volume):
    """[(page, where, message)] for every page of a volume, the intro's included."""
    out = []
    for kind, files in (("page", pages(volume)), ("intro", intro_pages(volume))):
        for p in files:
            name = f"{p.parent.name}/{p.stem}" if kind == "intro" else p.stem
            try:
                page = json.loads(p.read_text(encoding="utf-8"))
            except json.JSONDecodeError as e:
                out.append((name, "", f"not JSON: {e}"))
                continue
            out += [(name, where, msg) for where, msg in problems(page, kind)]
    return out


def read_pages(volume):
    """{page number: page} of the commentary; a page that is not JSON is left to check()."""
    out = {}
    for p in pages(volume):
        try:
            out[int(p.stem[5:])] = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    return out


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, (dict, list)):
        for v in o.values() if isinstance(o, dict) else o:
            yield from strings(v)


def lost_errata(by_page, errata):
    """The errata whose corrected words are no longer in their field (or, if the field has gone, on their page)."""
    out = []
    for e in errata:
        page = by_page.get(e["page"])
        if page is None:
            continue
        m = re.fullmatch(r"(\w+)\[(\d+)\]\.(\w+)", e["field"])
        block = page.get(m[1]) if m else None
        held = block[int(m[2])].get(m[3]) if block and int(m[2]) < len(block) else None
        if e["text"] not in (held or "\n".join(strings(page))):
            out.append(e)
    return out


def copied_verses(by_page):
    """[(page, earlier page, chapter, verse)]: the same verse in nearly the same Latin on both."""
    seen, out = defaultdict(list), []
    for n, page in sorted(by_page.items()):
        for v in page.get("verses") or []:
            key, latin = (v.get("chapter"), v.get("verse_number")), v.get("latin") or ""
            out += [(n, m, *key) for m, text in seen[key]
                    if m != n and len(latin) > 30 and SequenceMatcher(None, text, latin, autojunk=False).ratio() > .9]
            seen[key].append((n, latin))
    return out


def doubled_phrases(by_page, size=8, within=20):
    """[(page, words)]: `size` words that come again a few words later in the same comment."""
    out = []
    for n, page in sorted(by_page.items()):
        for c in page.get("commentary") or []:
            words, at = re.findall(r"\w+", (c.get("french_commentary") or "").lower()), {}
            for i in range(len(words) - size + 1):
                key = tuple(words[i:i + size])
                if key in at and size <= i - at[key] <= within:
                    out.append((n, " ".join(key)))
                    break
                at[key] = i
    return out


def main(argv):
    vols = volumes_of([a for a in argv if not a.startswith("--")])
    if not vols:
        sys.exit(__doc__)
    failed = False
    for vol in vols:
        found = check(vol)
        total = len(pages(vol)) + len(intro_pages(vol))
        bad = {name for name, _, _ in found}
        failed |= bool(bad)
        print(f"{vol}: {total} pages, " + (f"{len(bad)} with problems" if bad else "all right"))
        kinds = defaultdict(list)
        for name, where, msg in found:
            key = (re.sub(r"\[\d+\]", "[]", where), re.sub(r"[\"'\[(].*[\"'\])]|\d+", "", msg))
            kinds[key].append(f"  {name} {where} {msg}")
        for (where, _), lines in sorted(kinds.items(), key=lambda kv: -len(kv[1])):
            if "--all" in argv:
                print("\n".join(lines))
            else:
                print(f"  {len(lines):5} {lines[0].strip()}")
        by_page, errata = read_pages(vol), DATA / vol / "errata.json"
        for e in lost_errata(by_page, json.loads(errata.read_text(encoding="utf-8")) if errata.exists() else []):
            failed = True
            print(f"  erratum undone: page_{e['page']:04d} {e['field']}: {e['text']!r} is gone")
        for n, m, chapter, verse in copied_verses(by_page):
            print(f"  to look at: verse {chapter}:{verse} on page_{m:04d} and again on page_{n:04d}")
        for n, words in doubled_phrases(by_page):
            print(f"  to look at: page_{n:04d} has twice: {words}")
    return failed


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
