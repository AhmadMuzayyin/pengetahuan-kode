#!/bin/sh
INDEKS="/home/dev/Documents/pengetahuan-kode/learned/README.md"
[ -r "$INDEKS" ] || exit 0
JUMLAH=$(grep -c '^- \[' "$INDEKS" 2>/dev/null || echo 0)
[ "$JUMLAH" -gt 0 ] || exit 0
printf 'Teknik terbukti yang sudah tercatat (%s). Periksa ini sebelum merancang pendekatan baru, dan sebelum menulis "biasanya begini" tanpa bukti. Berkasnya ada di %s:\n\n' \
  "$JUMLAH" "$(dirname "$INDEKS")"
grep '^- \[' "$INDEKS"
printf '\nTeknik baru yang terbukti dicatat lewat skill pengetahuan-terbukti.\n'
