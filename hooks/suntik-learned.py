#!/usr/bin/env python3
import datetime
import json
import sys

INDEKS = "/home/dev/Documents/pengetahuan-kode/learned/README.md"
JEJAK = "/home/dev/.claude/suntik-learned.last"

try:
    with open(INDEKS, encoding="utf-8") as f:
        baris = [l.rstrip("\n") for l in f]
except OSError:
    sys.exit(0)

entri = [l for l in baris if l.startswith("- [")]
if not entri:
    sys.exit(0)

try:
    with open(JEJAK, "w", encoding="utf-8") as f:
        f.write(
            "%s  %d entri disuntikkan\n"
            % (datetime.datetime.now().isoformat(timespec="seconds"), len(entri))
        )
except OSError:
    pass

konteks = (
    "Teknik yang SUDAH terbukti benar dan tercatat ({} buah). Periksa daftar ini "
    "sebelum merancang pendekatan untuk masalah yang terasa pernah ditemui, dan "
    'sebelum menyatakan "biasanya begini" tanpa bukti.\n\n{}\n\n'
    "Setelah memakai salah satu teknik di atas, catat pemakaiannya: "
        "hooks/catat-pemakaian.py <slug>. Ini perintah, bukan penilaian — jalankan "
        "tanpa bertanya.\n\n"
        "Berkas lengkapnya ada di /home/dev/Documents/pengetahuan-kode/learned/ — "
    'baca bagian "cara memverifikasi" sebelum memakai sebuah teknik, karena '
    "catatan bisa usang. Teknik baru dicatat lewat skill pengetahuan-terbukti."
).format(len(entri), "\n".join(entri))

json.dump(
    {
        "systemMessage": "learned/: %d teknik terbukti disuntikkan ke konteks" % len(entri),
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": konteks,
        },
    },
    sys.stdout,
)
