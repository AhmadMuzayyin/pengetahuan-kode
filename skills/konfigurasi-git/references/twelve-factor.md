# Dua belas faktor

Ringkasan dari 12factor.net, dengan uji lakmus praktis untuk masing-masing.
Baca juga tiga titik di SKILL.md di mana aturan proyek user menang atas faktor
ini.

## I. Basis kode

Satu basis kode dilacak version control, banyak deploy.

Selalu ada korelasi satu-ke-satu antara basis kode dan aplikasi. Kalau ada
beberapa basis kode, itu bukan satu aplikasi — itu sistem terdistribusi, dan
tiap komponennya adalah aplikasi sendiri.

Dua aplikasi berbagi kode yang sama adalah pelanggaran. Solusinya: pisahkan
kode bersama jadi pustaka yang disertakan lewat manajer dependensi.

Satu basis kode, tapi banyak deploy. Deploy adalah instance aplikasi yang
berjalan — produksi, staging, laptop tiap developer.

**Uji:** apakah ada kode yang disalin antar repo? Kalau ya, itu kandidat
pustaka.

## II. Dependensi

Deklarasikan dependensi secara eksplisit, dan isolasi.

Jangan pernah mengandalkan keberadaan implisit paket sistem. Semua dependensi
dideklarasikan lengkap dan persis lewat manifest, dan saat eksekusi dipakai
alat isolasi supaya tidak ada dependensi implisit yang "merembes" dari sistem
sekitar.

Deklarasi lengkap itu berlaku sama di produksi dan di dev.

**Uji:** di mesin bersih yang hanya punya runtime bahasanya, apakah aplikasi
bisa jalan dengan satu perintah instalasi?

Untuk Node: `npm ci` memakai lockfile apa adanya; `npm install` boleh menulis
ulang lockfile. Di CI dan produksi selalu `npm ci`.

## III. Config

Simpan config di environment.

Config adalah segala yang berbeda antar deploy: handle sumber daya database dan
layanan pendukung, kredensial layanan luar, nilai per-deploy seperti hostname.

Menyimpan config sebagai konstanta di kode adalah pelanggaran. Config sangat
berbeda antar deploy; kode tidak.

**Uji lakmus:** bisakah basis kode dijadikan open source saat ini juga, tanpa
membocorkan satu kredensial pun?

Yang **bukan** config dalam arti ini: pengaturan internal aplikasi yang tidak
berbeda antar deploy, misalnya tabel rute atau cara modul disambungkan. Itu
tempatnya di kode.

## IV. Layanan pendukung

Perlakukan layanan pendukung sebagai sumber daya yang dilekatkan.

Layanan pendukung adalah apa pun yang dipakai aplikasi lewat jaringan: database,
antrian pesan, SMTP, cache.

Kode tidak boleh membedakan layanan lokal dan layanan pihak ketiga. Bagi
aplikasi, keduanya sama: sumber daya yang dilekatkan, diakses lewat URL atau
kredensial yang disimpan di config.

Akibatnya: menukar database lokal dengan yang dikelola pihak lain seharusnya
hanya mengubah config, tanpa menyentuh kode.

**Uji:** bisakah DB ditukar dengan hanya mengubah env?

## V. Build, release, run

Pisahkan tegas tahap build dan run.

Tiga tahap:
1. **Build** mengubah repo jadi bundel yang bisa dieksekusi — mengambil
   dependensi, mengompilasi binary dan aset, dari commit tertentu.
2. **Release** menggabungkan build dengan config deploy tujuan. Hasilnya siap
   dieksekusi.
3. **Run** menjalankan aplikasi di lingkungan eksekusi.

Pemisahan ini tegas: mustahil mengubah kode di runtime, karena tidak ada jalan
memropagasikannya balik ke tahap build.

Tiap release punya identitas unik dan tidak pernah diubah setelah dibuat.
Perubahan apa pun berarti release baru.

**Uji:** bisakah rollback ke release sebelumnya tanpa build ulang?

## VI. Proses

Jalankan aplikasi sebagai satu atau lebih proses stateless.

Proses bersifat stateless dan tidak berbagi apa pun. Data yang harus bertahan
disimpan di layanan pendukung yang stateful, biasanya database.

Memori dan filesystem proses boleh dipakai sebagai cache singkat untuk satu
transaksi — misalnya mengunduh file besar, mengolahnya, lalu menyimpan
hasilnya ke database. Tapi jangan pernah menganggap yang di-cache akan ada lagi
di request atau job berikutnya.

**Uji:** kalau proses dimatikan dan diganti yang baru di tengah jalan, apakah
ada data yang hilang?

## VII. Port binding

Ekspor layanan lewat port binding.

Aplikasi sepenuhnya mandiri dan tidak bergantung pada webserver yang
disuntikkan lingkungan eksekusi. Aplikasi mengekspor HTTP dengan mengikat diri
ke sebuah port dan mendengarkan request di situ.

Di deploy, lapisan routing yang mengarahkan request dari hostname publik ke
proses yang terikat port.

**Uji:** apakah `npm start` lalu buka `localhost:PORT` sudah cukup untuk
menjalankan layanan?

## VIII. Konkurensi

Skala keluar lewat model proses.

Proses adalah warga kelas satu. Arsitek aplikasi menugaskan tiap jenis kerja ke
jenis proses: request HTTP ke proses web, tugas latar panjang ke proses worker.

Model ini tidak menghalangi proses individual memakai thread di dalamnya, tapi
penskalaan dilakukan dengan menambah proses, bukan membesarkan satu proses.

Aplikasi tidak boleh men-daemonize dirinya sendiri atau menulis file PID;
serahkan ke manajer proses.

**Uji:** apakah menambah beban bisa dijawab dengan menjalankan lebih banyak
proses dari jenis yang sama?

## IX. Disposability

Maksimalkan ketahanan dengan start cepat dan shutdown anggun.

Proses bisa dimulai atau dihentikan kapan saja. Waktu start diminimalkan —
idealnya beberapa detik dari perintah sampai siap menerima request.

Shutdown anggun saat menerima SIGTERM: berhenti mendengarkan port (menolak
request baru), biarkan request yang sedang jalan selesai, lalu keluar. Untuk
worker: kembalikan job ke antrian.

Proses juga harus tahan terhadap mati mendadak, misalnya karena perangkatnya
gagal. Job dibuat idempoten atau transaksional supaya aman dijalankan ulang.

**Uji:** apakah `SIGTERM` di tengah request menyebabkan request itu gagal?

## X. Dev/prod parity

Jaga dev, staging, dan produksi semirip mungkin.

Tiga jurang yang harus dipersempit:
- **Waktu** — kode ditulis hari ini, dideploy dalam jam atau menit, bukan bulan.
- **Personel** — yang menulis kode terlibat dalam deploy dan memantau
  perilakunya di produksi.
- **Alat** — stack dev sedekat mungkin dengan produksi.

Jurang alat paling sering muncul pada layanan pendukung: SQLite di dev tapi
PostgreSQL di produksi, cache di memori di dev tapi Redis di produksi.
Perbedaan kecil antar implementasi bisa membuat kode yang jalan di dev gagal di
produksi.

Catatan: aturan user memperlebar jurang alat secara sadar. Lihat SKILL.md.

## XI. Log

Perlakukan log sebagai aliran peristiwa.

Log adalah aliran peristiwa berurutan waktu yang dikumpulkan dari output semua
proses dan layanan pendukung. Bentuk mentahnya teks, satu peristiwa per baris.

Aplikasi **tidak pernah** mengurus routing atau penyimpanan aliran outputnya.
Jangan menulis atau mengelola file log. Tiap proses menulis aliran
peristiwanya, tanpa buffer, ke `stdout`.

Di dev, developer melihat aliran itu di terminal. Di staging dan produksi,
lingkungan eksekusi yang menangkap, menggabungkan, dan mengarahkannya.

**Uji:** apakah aplikasi punya kode yang membuka file log atau merotasinya?
Kalau ya, itu pelanggaran.

## XII. Proses admin

Jalankan tugas admin sebagai proses sekali jalan.

Tugas sekali jalan — migrasi database, konsol REPL, skrip perbaikan data —
dijalankan di lingkungan yang **identik** dengan proses panjang biasa:
terhadap release yang sama, dengan basis kode dan config yang sama.

Kode admin ikut dikirim bersama kode aplikasi, supaya tidak ada masalah
sinkronisasi.

Catatan: untuk migrasi database, aturan user menggantikan faktor ini. Lihat
SKILL.md.
