#!/usr/bin/env python3
import datetime
import glob
import os
import re
import sys

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "learned")

def main():
    if len(sys.argv) < 2:
        sys.exit("pakai: catat-pemakaian.py <slug> [slug ...]")
    hari = datetime.date.today().isoformat()
    tersedia = {
        os.path.splitext(os.path.basename(p))[0]: p
        for p in glob.glob(os.path.join(DIR, "*.md"))
        if os.path.basename(p) != "README.md"
    }
    keluar = 0
    for slug in sys.argv[1:]:
        berkas = tersedia.get(slug)
        if berkas is None:
            print("tidak ada: %s (pilihan: %s)" % (slug, ", ".join(sorted(tersedia))))
            keluar = 1
            continue
        teks = open(berkas, encoding="utf-8").read()
        cocok = re.search(r"^dipakai:(.*)$", teks, re.M)
        if cocok is None:
            print("tanpa baris dipakai: %s" % berkas)
            keluar = 1
            continue
        tanggal = [x.strip() for x in cocok.group(1).split(",") if x.strip()]
        if hari in tanggal:
            print("sudah tercatat hari ini: %s" % slug)
            continue
        tanggal.append(hari)
        teks = teks[:cocok.start()] + "dipakai: " + ", ".join(tanggal) + teks[cocok.end():]
        open(berkas, "w", encoding="utf-8").write(teks)
        print("tercatat: %s (%d kali)" % (slug, len(tanggal)))
    sys.exit(keluar)

main()
