#!/usr/bin/env python3
"""Download a volume's page images from the Austrian National Library (IIIF, one JPEG per page, full size).

    python3 fetch_onb.py                 the first edition, with both editions of Genesis (VOLS)
    python3 fetch_onb.py <folder>=<Z id>...    or a Munich id (bsb...), for the later editions Vienna lacks
    python3 fetch_onb.py --missing       only write the log of the images not there (also written after each volume)

Into calmet_onb/<folder>/page_NNNN.jpg (NNNN = the library's image number), with manifest.json, the
library's record. Resumable: images already there are skipped. Terms: "No copyright, non-commercial use only"
(rightsstatements.org NoC-NC). The images stay on this machine.
"""
import concurrent.futures as cf
import json
import shutil
import sys
import time
import urllib.request
from pathlib import Path

OUT = Path("/Volumes/muzik4djay/commentary/archive/calmet_onb")   # the SD card (~/Data/31.01-calmet/onb links here)
KEEP_FREE = 4 * 10**9   # stop before the card has less than this left
VOLS = {"47_matthieu_1715": "Z176735603", "48_marc_luc_1715": "Z176735706", "50_jean_1715": "Z176735809",
        "51_actes_1715": "Z176735901", "52_paul_1_1716": "Z176736000", "55_paul_2_1716": "Z176736103",
        "66_epitres_canoniques_apocalypse_1716": "Z176736206",
        "01_genese_1715_2e_ed": "Z137225505", "01_genese_1707": "Z176073801", "02_exode_levitique_1708": "Z176073904",
        "04_nombres_deuteronome_1709": "Z176074003", "06_josue_juges_ruth_1711": "Z176074106",
        "09_rois_1_2_3_1711": "Z176074209", "12_rois_4_paralipomenes_1712": "Z176074301",
        "15_esdras_tobie_judith_esther_1712": "Z176074404", "20_job_1712": "Z176074507",
        "21_psaumes_1_1713": "Z176734702", "21_psaumes_2_1713": "Z176734805", "22_proverbes_sagesse_1713": "Z176734908",
        "26_ecclesiastique_1714": "Z176735007", "27_isaie_1714": "Z17673510X", "28_jeremie_baruch_1714": "Z176735202",
        "31_ezechiel_daniel_1715": "Z176735305", "33_petits_prophetes_1715": "Z176735408", "45_maccabees_1712": "Z176735500"}


def get(url):
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8"}), timeout=90) as r:
                return r.read()
        except OSError:
            if i == 4:
                raise
            time.sleep(5 * 2 ** i)


def page(job):
    url, out = job
    if shutil.disk_usage(OUT).free < KEEP_FREE:
        return f"{out.name}: card nearly full"
    try:
        b = get(url)
    except OSError as e:   # one page the server cannot give does not stop the volume
        return f"{out.name}: {e}"
    if b[:2] != b"\xff\xd8" or b[-2:] != b"\xff\xd9":
        return f"{out.name}: not a whole JPEG"
    tmp = out.with_suffix(".part")
    tmp.write_bytes(b)
    tmp.rename(out)


def number(url):
    """The image number in an address: .../<Z id>/00021/full/... (Vienna), .../bsb11408794_00021/full/... (Munich)."""
    return int(url.split("/")[-5].rpartition("_")[2])


def log_missing():
    """docs/editions/missing_images.tsv, and a copy beside the images: every image a manifest names that is not there,
    with its address. Volumes still downloading are in it too; running the download again tries them all again."""
    rows = ["folder\tid\timage\tof\turl"]
    for m in sorted(OUT.glob("*/manifest.json")):
        urls = [c["images"][0]["resource"]["@id"] for c in json.loads(m.read_text())["sequences"][0]["canvases"]]
        for u in urls:
            n = number(u)
            if not (m.parent / f"page_{n:04d}.jpg").exists():
                rows.append(f"{m.parent.name}\t{u.split('/')[-6]}\t{n}\t{len(urls)}\t{u}")
    for f in (Path(__file__).resolve().parent.parent / "docs/editions/missing_images.tsv", OUT / "missing_images.tsv"):
        if f.parent.is_dir():  # docs/editions is not in git: absent from another checkout
            f.write_text("\n".join(rows) + "\n")
    return len(rows) - 1


def volume(name, z):
    if not OUT.is_dir():
        sys.exit(f"{OUT} is not there: is the card in?")
    d = OUT / name
    d.mkdir(parents=True, exist_ok=True)
    m = d / "manifest.json"
    if not m.exists():
        m.write_bytes(get(f"https://api.digitale-sammlungen.de/iiif/presentation/v2/{z}/manifest" if z.startswith("bsb") else
                          f"https://iiif.onb.ac.at/presentation/ABO/{z}/manifest"))
    urls = [c["images"][0]["resource"]["@id"] for c in json.loads(m.read_text())["sequences"][0]["canvases"]]
    jobs = [(u, d / f"page_{number(u):04d}.jpg") for u in urls]
    todo = [j for j in jobs if not j[1].exists()]
    with cf.ThreadPoolExecutor(3) as ex:
        bad = [r for r in ex.map(page, todo) if r]
    have = sum(j[1].exists() for j in jobs)
    print(f"{name} {z}: {have}/{len(jobs)} images" + (f", BAD {bad}" if bad else ""), flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["--missing"]:
        sys.exit(print(log_missing(), "images missing"))
    for n, z in (dict(a.split("=") for a in sys.argv[1:]) or VOLS).items():
        volume(n, z)
        log_missing()
