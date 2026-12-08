---
name: verifikasi-rewrite-dengan-harness
ringkas: Buktikan rewrite setara dengan menjalankan implementasi lama dan baru berdampingan di atas DB kembar, lalu bandingkan respons dan snapshot DB
tanggal: 2026-11-14
asal: port backend Flask ke Node
dipakai:
---

## Teknik

Jangan menyatakan sebuah port atau rewrite "setara" berdasarkan pembacaan kode.
Buktikan dengan harness:

1. Buat dua database kembar dari **satu dump yang sama**, lalu sanitasi:
   arahkan host perangkat luar ke alamat mati (`192.0.2.1`) dan kosongkan token
   layanan pihak ketiga. Tanpa ini, pengujian punya efek keluar.
2. Jalankan kedua implementasi bersamaan di port berbeda, masing-masing
   terhubung ke DB kembarnya sendiri.
3. Patok token sesi (misalnya `cmp_<role>`) supaya autentikasi tidak jadi
   variabel.
4. Panggil tiap endpoint di kedua sisi, lalu bandingkan **respons JSON dan
   snapshot DB sesudahnya**.
5. Laporkan hasilnya sebagai angka: 68/71, 47/48. Setiap selisih dijelaskan
   dan diputuskan: bug baru, atau perbaikan sengaja atas bug lama.

## Kenapa tebakan yang wajar justru salah

Tebakan wajarnya: baca kedua implementasi, pastikan logikanya sama, tulis unit
test untuk bagian yang rumit. Itu gagal karena dua hal.

**Efek samping tidak terlihat di respons.** Dua implementasi bisa mengembalikan
JSON identik sambil menulis hal berbeda ke database. Hanya perbandingan
snapshot DB yang menangkapnya.

**Bug lama ikut terbawa tanpa disadari.** Tanpa pembanding, tidak ada yang
memaksa memutuskan apakah sebuah perbedaan itu regresi atau perbaikan. Dalam
kasus asalnya ditemukan bug di implementasi lama yang sengaja **tidak** ditiru
— dan keputusan itu hanya mungkin karena perbedaannya terdeteksi.

## Cara memverifikasi

Ambil satu endpoint yang sudah dianggap setara. Panggil di kedua sisi dengan
input identik, lalu `diff` respons dan `diff` dump tabel yang disentuhnya.
Kalau keduanya kosong, harness-nya bekerja. Kalau harness belum ada, bangun
untuk satu endpoint dulu sebelum memutuskan memakai pola ini untuk semuanya.

## Batas

- Butuh implementasi lama yang masih bisa dijalankan. Kalau sudah dihapus,
  pola ini tidak bisa dipakai — jadi bangun harness **sebelum** menghapusnya.
- Tidak menangkap perbedaan yang hanya muncul pada beban tinggi atau balapan
  antar proses.
- Perbedaan berbasis waktu (ID, timestamp, tunggakan yang dihitung dari
  tanggal) akan selalu berbeda; kecualikan secara eksplisit, jangan diabaikan
  diam-diam.
- Skrip harness mudah hilang kalau ditaruh di folder sementara. Simpan di repo
  kalau polanya akan dipakai lagi.
