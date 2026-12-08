---
name: konfigurasi-git
description: Aturan konfigurasi, environment, proses, log, dan riwayat perubahan — twelve-factor, config lewat env bukan konstanta, pemisahan build/release/run, proses stateless, log sebagai aliran, plus struktur commit dan aturan rebase. Pakai saat menyentuh .env, file config, Dockerfile, compose, pipeline deploy, saat menyusun commit, atau saat menata riwayat dan branch.
---

# Konfigurasi dan riwayat

Sumber: The Twelve-Factor App (12 halaman resmi), Pro Git ed. 2,
Conventional Commits 1.0.0.

## Uji lakmus config

Satu pertanyaan yang menyelesaikan hampir semua perdebatan soal config:

> **Bisakah basis kode ini dijadikan open source saat ini juga, tanpa
> membocorkan satu kredensial pun?**

Kalau tidak bisa, config-nya belum terpisah dari kode.

Config = segala yang berbeda antar deploy: handle sumber daya ke database dan
layanan pendukung, kredensial layanan luar, hostname per deploy.

**Bukan** config dalam arti ini: pengaturan internal aplikasi yang tidak
berbeda antar deploy — misalnya tabel rute. Itu memang tempatnya di kode.

## Dua belas aturan, diringkas

Rinciannya di `references/twelve-factor.md`.

| # | Aturan | Pelanggaran yang sering |
|---|---|---|
| I | Satu basis kode, banyak deploy | Dua aplikasi berbagi kode yang sama. Yang benar: pisahkan jadi pustaka lewat manajer dependensi |
| II | Deklarasikan dependensi eksplisit dan isolasi | Mengandalkan paket yang kebetulan ada di sistem |
| III | Config di environment | Kredensial sebagai konstanta di kode |
| IV | Layanan pendukung = sumber daya yang dilekatkan | Kode membedakan DB lokal dan DB pihak ketiga. Harusnya sama: URL dari config |
| V | Pisahkan build, release, run secara tegas | Mengubah kode di runtime; release tanpa versi yang bisa di-rollback |
| VI | Proses stateless dan tidak berbagi apa pun | Menganggap cache di memori atau file di disk akan ada lagi di request berikutnya |
| VII | Ekspor layanan lewat port binding | Bergantung pada webserver yang disuntikkan lingkungan |
| VIII | Skala lewat model proses | Satu proses raksasa yang semua jenis kerjanya dicampur |
| IX | Disposability: start cepat, shutdown anggun | Tidak menangani SIGTERM; request panjang yang tidak bisa dihentikan |
| X | Dev dan produksi semirip mungkin | Stack dev berbeda dari produksi |
| XI | Log sebagai aliran peristiwa ke stdout | Aplikasi menulis dan mengelola file log sendiri |
| XII | Tugas admin sebagai proses sekali jalan | Skrip admin yang tidak ikut dikirim bersama kodenya |

## Tiga titik di mana aturan proyek user menang

Ini bagian yang paling mudah salah. Twelve-factor adalah dasar, bukan hukum,
dan di tiga titik berikut aturan user sudah memutuskan lain. **Ikuti aturan
user, jangan twelve-factor.**

### 1. Migrasi database — faktor XII kalah

Faktor XII mengasumsikan skrip migrasi ikut dikirim bersama kode aplikasi.

Aturan user berbeda dan lebih tegas: struktur database **hanya** ada di
`<service>/database/schema.sql`, selalu identik dengan produksi. Setiap
perubahan DB: ubah `schema.sql` langsung, lalu **berikan SQL `ALTER` di chat**.
Jangan pernah membuat file migrasi terpisah.

Alasannya empiris, bukan preferensi: pernah ada 199 file migrasi dan
`APPLY_MANUALLY_*` di repo, dan skema repo sudah menyimpang dari produksi.
Semuanya dihapus, dan `schema.sql` dibangun ulang dari backup produksi.

### 2. Dev/prod parity — faktor X sebagian kalah

Faktor X menginginkan stack dev semirip mungkin dengan produksi.

Aturan user: aplikasi dijalankan dengan `npm run` di dev; Docker hanya untuk
infrastruktur (MySQL, Redis, MongoDB) dan untuk uji sebelum produksi.

Itu memang memperlebar jurang alat secara sadar, demi kecepatan kerja
sehari-hari. Jangan usulkan menjalankan service aplikasi di Docker untuk dev,
dan jangan ubah compose produksi untuk keperluan dev.

### 3. Infrastruktur — jangan dibuat

Aturan `CLAUDE.md`: jangan membuat file Docker, Docker Compose, atau file
container/service lain kecuali diminta. Khususnya: **jangan pernah** menambah
container database atau file compose terpisah. Anggap database sudah ada, dan
sambungkan lewat variabel environment yang sudah dipakai proyek.

Jadi saat twelve-factor menyarankan "lekatkan layanan pendukung", yang
dikerjakan adalah membaca env yang ada — bukan menyediakan layanannya.

## Riwayat perubahan

Rinciannya di `references/git.md`.

### Aturan emas rebase

Dari Pro Git, dan ini satu-satunya aturan rebase yang benar-benar keras:

> **Jangan me-rebase commit yang sudah ada di luar repositori kamu dan yang
> mungkin sudah dijadikan dasar kerja orang lain.**

Rebase membuang commit lama dan membuat commit baru yang mirip tapi berbeda.
Kalau orang lain sudah menarik commit itu dan bekerja di atasnya, mereka harus
menggabungkan ulang dan riwayatnya jadi berantakan.

### Satu commit satu maksud

Satu commit mengerjakan satu perubahan yang bisa dijelaskan dalam satu kalimat.
Jangan campur perubahan format besar dengan perubahan fungsional dalam satu
commit — itu membuat diff sulit dibaca, dan merge serta rollback jadi rumit.

### Format Conventional Commits

```
<tipe>[(scope) opsional]: <deskripsi>

[body opsional]

[footer opsional]
```

Tipe: `feat` (fitur baru), `fix` (perbaikan bug), lalu `build`, `chore`, `ci`,
`docs`, `style`, `refactor`, `perf`, `test`. Perubahan yang memutus
kompatibilitas ditandai `!` setelah tipe atau footer `BREAKING CHANGE:`.

### Aturan pesan commit untuk user ini

Dari `CLAUDE.md`, dan ini mengikat:

- **Selalu berikan pesan commit formal bahasa Indonesia** setiap selesai satu
  update, siap dipakai.
- Memberi pesan **bukan** berarti commit. Jalankan `git commit` hanya kalau
  user meminta.
- **Jangan menyentuh remote GitHub user**: tanpa push, tanpa membuka atau
  mengubah PR, tanpa komentar, tanpa perintah `gh` yang menulis. Kalau PR
  dibutuhkan, serahkan teks deskripsinya.
- **Jangan tulis anotasi penjelasan di dalam pesan commit** melebihi yang
  diperlukan; aturan "tanpa komentar penjelasan" berlaku juga untuk pesan
  commit.

## Rahasia

- Jangan commit file yang kemungkinan memuat rahasia: `.env`,
  `credentials.json`, `settings.local.json`, keystore, kunci privat. Kalau user
  memintanya secara khusus, peringatkan dulu.
- Rahasia build disimpan di luar repo (untuk user ini: `~/Documents/identities`),
  dan salinan di repo hanya salinan.
- Jangan tulis nilai kredensial ke dalam dokumentasi, memori, atau catatan.
  Tulis di mana mencarinya, bukan nilainya.

## Referensi

- `references/twelve-factor.md` — dua belas faktor, lengkap dengan uji lakmus
- `references/git.md` — commit, branch, rebase vs merge, Conventional Commits
