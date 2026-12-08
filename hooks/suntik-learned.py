#!/usr/bin/env python3
import json
import sys

INDEKS = "/home/dev/Documents/pengetahuan-kode/learned/README.md"

try:
    with open(INDEKS, encoding="utf-8") as f:
        baris = [l.rstrip("\n") for l in f]
except OSError:
    sys.exit(0)

entri = [l for l in baris if l.startswith("- [")]
if not entri:
    sys.exit(0)

konteks = (
    "Teknik yang SUDAH terbukti benar dan tercatat ({} buah). Periksa daftar ini "
    "sebelum merancang pendekatan untuk masalah yang terasa pernah ditemui, dan "
    'sebelum menyatakan "biasanya begini" tanpa bukti.\n\n{}\n\n'
    "Berkas lengkapnya ada di /home/dev/Documents/pengetahuan-kode/learned/ — "
    "baca bagian \"cara memverifikasi\" sebelum memakai sebuah teknik, karena "
    "catatan bisa usang. Teknik baru dicatat lewat skill pengetahuan-terbukti."
).format(len(entri), "\n".join(entri))

json.dump(
    {
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": konteks,
        }
    },
    sys.stdout,
)
