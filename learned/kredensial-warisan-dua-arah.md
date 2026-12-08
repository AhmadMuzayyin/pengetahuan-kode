---
name: kredensial-warisan-dua-arah
ringkas: Format kredensial atau token warisan yang ditulis ulang di bahasa lain harus diuji bolak-balik terhadap implementasi aslinya
tanggal: 2026-11-14
asal: hash password werkzeug diimplementasikan ulang di Node
dipakai:
---

## Teknik

Saat format kredensial warisan (hash password, token sesi, tanda tangan)
diimplementasikan ulang di bahasa atau pustaka lain, uji **dua arah** terhadap
implementasi aslinya:

1. Nilai yang dihasilkan implementasi baru harus diterima implementasi lama.
2. Nilai yang dihasilkan implementasi lama harus diterima implementasi baru.

Pengujiannya terhadap implementasi aslinya yang benar-benar dijalankan, bukan
terhadap unit test yang ditulis sendiri.

Selama masa peralihan, simpan sesi di penyimpanan yang dibaca kedua sisi
(misalnya tabel `sessions`) supaya token lama tetap sah dan tidak ada yang
dipaksa login ulang.

## Kenapa tebakan yang wajar justru salah

Tebakan wajarnya: cukup pastikan implementasi baru bisa **memverifikasi** hash
lama. Itu yang langsung terlihat gagal kalau salah, jadi terasa cukup.

Tapi arah sebaliknya tidak pernah diuji, dan kegagalannya tertunda. Hash baru
yang dibuat implementasi baru bisa tidak terbaca oleh bagian sistem lama yang
masih berjalan — dan itu baru muncul berbulan-bulan kemudian, pada user yang
kebetulan mengganti password. Saat itu terjadi, penyebabnya sudah sangat jauh
dari gejalanya.

## Cara memverifikasi

Buat satu kredensial di implementasi baru, lalu verifikasi dengan implementasi
lama yang dijalankan sungguhan. Lalu kebalikannya. Dua-duanya harus lulus.
Untuk Python/Node, menjalankan satu skrip pendek di venv aslinya sudah cukup.

## Batas

- Hanya berlaku selama kedua implementasi masih hidup bersamaan. Setelah yang
  lama benar-benar mati, hanya arah verifikasi yang penting.
- Tidak berlaku kalau memang direncanakan memaksa semua user mengatur ulang
  kredensialnya — tapi keputusan itu harus eksplisit, bukan akibat kelalaian.
- Jangan tulis nilai kredensial atau sidik jarinya ke dalam catatan, tes yang
  di-commit, atau dokumentasi.
