# Indeks teknik terbukti

Satu baris per teknik. Baca ini dulu sebelum merancang pendekatan baru.

- [Buktikan rewrite setara dengan harness pembanding](verifikasi-rewrite-dengan-harness.md) — dua implementasi, DB kembar dari satu dump, bandingkan respons DAN snapshot DB
- [Format kredensial warisan diuji dua arah](kredensial-warisan-dua-arah.md) — hash buatan implementasi baru harus lolos di yang lama, dan sebaliknya
- [Resolusi gagal harus terlihat, bukan jatuh ke default](jangan-default-saat-resolusi-gagal.md) — fallback diam-diam mengirim perintah ke sasaran yang salah
