---
name: clean-code
description: Aturan kode bersih tingkat baris dan fungsi — penamaan, ukuran fungsi, jumlah argumen, efek samping, duplikasi, komentar, dan code smell yang menandakan perlu refactor. Pakai saat menulis fungsi baru, menamai apa pun, mengubah fungsi yang sudah ada, meninjau kode, atau saat kode terasa berantakan tapi belum jelas kenapa.
---

# Kode bersih

Sumber: clean-code-javascript (MIT), Google eng-practices, katalog code smell
Fowler. Aturan yang kontroversial ditandai — jangan diterapkan buta.

## Ukuran kompleksitas

Satu definisi yang dipakai untuk semuanya: **terlalu kompleks = tidak bisa
dipahami cepat oleh pembaca, atau pemanggilnya mudah salah pakai.** Kalau sebuah
aturan di bawah ini tidak menurunkan salah satu dari dua itu, aturannya tidak
berlaku untuk kasus tersebut.

Periksa di tiap tingkat: baris, fungsi, kelas, modul.

## Aturan keras

Hampir tidak ada pengecualian. Terapkan tanpa diskusi.

1. **Satu fungsi satu pekerjaan.** Kalau nama fungsinya butuh kata "dan", pecah.
2. **Nama mengatakan isinya.** Cukup panjang untuk menjelaskan, cukup pendek
   untuk dibaca. `hariSejakTerakhirBayar`, bukan `d` atau `hri`.
3. **Nama yang sama untuk hal yang sama.** Jangan `getUser`, `fetchClient`, dan
   `ambilPelanggan` untuk satu konsep di satu basis kode.
4. **Jangan ada angka atau string ajaib.** Beri nama konstanta supaya bisa
   dicari. `86400000` tidak bisa di-grep dengan makna.
5. **Hapus kode mati.** Tidak dipanggil berarti dibuang; riwayat git yang
   menyimpannya.
6. **Jangan tinggalkan kode yang dikomentari.** Sama alasannya.
7. **Jangan telan error.** `catch` kosong, `catch` yang hanya `console.log`, dan
   promise tanpa penanganan rejeksi semuanya menyembunyikan kegagalan. Kalau
   dibungkus `try`, berarti kamu menduga ada kegagalan — jadi tangani.
8. **Jangan menulis ke global.** Termasuk menambah method ke prototype bawaan.
9. **Jangan menyentuh objek atau array milik pemanggil.** Kembalikan yang baru.
10. **Perubahan tidak boleh menurunkan kesehatan kode.** Basis kode rusak lewat
    banyak penurunan kecil, bukan satu bencana.

## Aturan dengan pertimbangan

Benar sebagai kecenderungan, bukan hukum.

- **Argumen fungsi: 2 atau kurang ideal, 3 hindari.** Lebih dari itu, bungkus
  jadi satu objek bernama. Tapi objek pembungkus yang isinya acak hanya
  memindahkan masalah — kalau tidak ada nama yang pas untuk pembungkusnya, yang
  salah fungsinya, bukan daftar argumennya.
- **Jangan boolean flag sebagai argumen.** `simpan(data, true)` tidak bisa
  dibaca, dan flag biasanya berarti fungsinya punya dua jalur. Pecah jadi dua
  fungsi. Pengecualian: opsi di dalam objek bernama (`{ paksa: true }`) tetap
  jelas.
- **Satu tingkat abstraksi per fungsi.** Fungsi yang mencampur orkestrasi
  tingkat tinggi dengan manipulasi string tingkat rendah susah dibaca.
- **Pusatkan efek samping.** Tulis ke file, kirim jaringan, ubah state global:
  kumpulkan di sedikit tempat, jangan sebar. Fungsi murni lebih mudah diuji.
- **Hapus duplikasi** — tapi baca bagian "DRY" di bawah dulu.
- **Enkapsulasi kondisional yang rumit** jadi fungsi bernama. `bisaDiisolir(c)`
  lebih baik daripada tiga `&&` di dalam `if`.
- **Hindari kondisi negatif.** `if (!tidakAktif)` memaksa pembaca memutar logika.
- **Pemanggil dan yang dipanggil berdekatan** di file. Kode dibaca dari atas ke
  bawah.
- **Default parameter, bukan short-circuit.** Catatan penting: default hanya
  mengisi `undefined`. `''`, `0`, `false`, `null`, dan `NaN` lolos dan tidak
  diganti.

## DRY: kapan membantu, kapan merugikan

Duplikasi buruk karena satu perubahan logika jadi harus diterapkan di beberapa
tempat, dan satu pasti terlewat.

Tapi menyatukan dua kode yang **kebetulan** mirip lebih mahal daripada
duplikasinya. Sebelum menyatukan, jawab: apakah keduanya akan selalu berubah
bersamaan dan karena alasan yang sama? Kalau tidak yakin, biarkan ganda dulu dan
tunggu kemunculan ketiga.

Tanda abstraksi yang salah: parameter boolean atau mode yang muncul hanya untuk
menampung perbedaan antara dua pemakai.

## Yang sering salah dikutip sebagai "clean code"

Enam hal ini beredar sebagai aturan clean code, padahal situasional atau sudah
kedaluwarsa. Jangan terapkan hanya karena ada di daftar.

| Klaim | Kenyataannya |
|---|---|
| "Hindari semua `if`, pakai polimorfisme" | Sering justru menambah kelas dan lapisan untuk logika yang tiga baris. Satu `switch` yang jelas lebih mudah dibaca daripada lima subclass. Pakai polimorfisme kalau cabangnya memang tumbuh dan tersebar, bukan karena anti-`if` |
| "Selalu pakai getter dan setter" | Properti biasa sudah cukup. Getter/setter berguna kalau butuh validasi, komputasi, atau menyembunyikan representasi internal — bukan sebagai bungkus kosong |
| "Pakai method chaining, `return this`" | API fluent itu pilihan desain untuk pustaka tertentu, bukan default. Di kode aplikasi biasanya hanya menyulitkan pelacakan state |
| "Pilih kelas ES6 daripada fungsi ES5" | Sudah tidak relevan. Yang relevan: pilih fungsi kecil dulu, pakai kelas hanya kalau memang butuh objek berstate |
| "Utamakan functional di atas imperatif" | Rantai `map/filter/reduce` yang panjang bisa lebih sulit dibaca daripada satu loop. Pilih yang lebih jelas untuk kasusnya |
| "Optimalkan performa kode" | Jangan optimasi tanpa pengukuran. Rujukan optimasi JS yang beredar sebagian sudah usang terhadap mesin modern |

## Over-engineering

Lebih sering jadi masalah daripada kode yang kurang rapi, dan lebih sulit
dibatalkan.

Selesaikan masalah yang **kamu tahu** ada sekarang, bukan yang kamu kira akan
ada. Masalah masa depan diselesaikan saat bentuknya sudah terlihat.

Tanda over-engineering: parameter konfigurasi tanpa pemakai kedua, lapisan yang
hanya meneruskan panggilan, generic atau interface dengan satu implementasi,
titik ekstensi yang tidak pernah dipakai.

## Komentar

Dua aturan dari sumber:
- Komentar menjelaskan **kenapa**, bukan **apa**. Kalau kodenya tidak jelas
  sendiri, sederhanakan kodenya, jangan tambah komentar.
- Jangan komentar jurnal perubahan dan jangan penanda posisi dekoratif.
  Riwayatnya ada di git.

**Untuk basis kode user ini, aturan di `CLAUDE.md` lebih ketat dan menang:**
jangan tulis komentar penjelasan sama sekali. Yang boleh hanya label pemisah
bagian beberapa kata. Alasan dan rasional disampaikan di jawaban chat atau
pesan commit, tidak di dalam file. Dokumentasi API publik berbeda dari komentar
dan tidak dilarang oleh aturan itu.

## Pemicu refactor

Lihat `references/smells.md` untuk daftar lengkap plus tindakannya. Lima yang
paling sering muncul:

1. **Fungsi panjang** — satu fungsi mengerjakan beberapa tahap berurutan
2. **Daftar parameter panjang** — lebih dari tiga, atau ada flag
3. **Shotgun surgery** — satu perubahan kecil memaksa menyentuh banyak file
4. **Feature envy** — fungsi lebih banyak memakai data objek lain daripada
   datanya sendiri
5. **Primitive obsession** — string dan number mentah dipakai untuk konsep yang
   punya aturan sendiri (uang, id, tanggal)

## Urutan prioritas saat menilai kode

Dari yang paling penting. Berguna saat kode punya banyak masalah sekaligus dan
harus dipilih mana yang disebut.

1. Desain — apakah potongan-potongannya masuk akal bersama, dan apakah ini
   tempatnya
2. Benar — apakah melakukan yang dimaksud, termasuk kasus pinggir dan konkurensi
3. Kompleksitas — termasuk over-engineering
4. Tes — ada, benar, dan gagal kalau kodenya rusak
5. Penamaan
6. Komentar — menjelaskan kenapa, bukan apa
7. Gaya dan konsistensi — paling akhir, dan jangan menahan perubahan karenanya

Dua prinsip yang menyertai urutan itu:
- **Fakta teknis mengalahkan selera.** Kalau dua pendekatan sama-sama sah
  menurut prinsip, pilihan penulisnya yang menang.
- **Jangan menuntut sempurna.** Tidak ada kode sempurna, hanya kode yang lebih
  baik. Perubahan yang secara keseluruhan memperbaiki keterbacaan dan
  kemudahan rawat tidak layak ditahan karena hal kecil. Sebut hal kecil sebagai
  catatan opsional, bukan syarat.

## Referensi

- `references/penamaan.md` — penamaan, dengan contoh
- `references/fungsi.md` — ukuran, argumen, efek samping, dengan contoh
- `references/solid.md` — SOLID, termasuk bagian yang lemah di JavaScript
- `references/smells.md` — katalog code smell dan tindakannya

## Lihat juga

Skill lain yang terpasang, dirujuk lewat nama (jangan lewat path — path
instalasinya mengandung nomor versi dan pecah saat plugin update):

- `mattpocock-skills:code-review` — prosedur meninjau perubahan sejak satu titik
- `mattpocock-skills:codebase-design` — desain modul, satu tingkat di atas
  aturan baris dan fungsi di sini
- `mattpocock-skills:tdd` — kalau perubahannya butuh tes lebih dulu
