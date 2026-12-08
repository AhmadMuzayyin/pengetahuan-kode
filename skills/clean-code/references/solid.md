# SOLID

Lima prinsip tingkat kelas dan modul. Dua di antaranya lemah di JavaScript —
ditandai di bawah. Jangan pakai nama prinsip sebagai argumen; pakai alasan di
baliknya.

## S — Single Responsibility

Jangan sampai ada lebih dari satu alasan bagi sebuah kelas untuk berubah.

Tujuannya bukan keindahan, tapi mengurangi berapa kali satu kelas harus diubah.
Kelas yang punya banyak alasan berubah akan sering disentuh, dan setiap sentuhan
berisiko merusak pemakai lain yang tidak kamu pikirkan.

Uji praktis: sebutkan alasan-alasan kelas ini bisa berubah. Kalau alasannya
datang dari pihak yang berbeda (aturan billing berubah vs format laporan
berubah), pecah.

## O — Open/Closed

Entitas harus terbuka untuk ekstensi, tertutup untuk modifikasi. Artinya:
pemakai bisa menambah kemampuan tanpa mengubah kode yang sudah ada.

Hati-hati: prinsip ini paling sering dipakai untuk membenarkan titik ekstensi
yang tidak pernah dipakai. Tambahkan titik ekstensi ketika pemakai keduanya
sudah ada, bukan ketika kamu menduga akan ada.

## L — Liskov Substitution

Kalau S adalah subtipe T, objek T harus bisa diganti objek S tanpa merusak
kebenaran program.

Dalam praktik: subclass tidak boleh mempersempit apa yang diterima, memperlebar
apa yang dilempar, atau melanggar janji yang dibuat kelas induk. Contoh klasik
yang melanggar: `Persegi extends PersegiPanjang`, karena mengatur lebar pada
persegi juga mengubah tingginya, dan kode yang memakai persegi panjang tidak
menduga itu.

## I — Interface Segregation (lemah di JavaScript)

Pemakai tidak boleh dipaksa bergantung pada antarmuka yang tidak dipakainya.

JavaScript tidak punya interface, jadi prinsip ini berlaku sebagai kontrak
implisit lewat duck typing. Bentuk nyatanya: jangan memaksa pemanggil mengirim
objek konfigurasi besar yang sebagian besar isinya tidak relevan untuk kasusnya.

Di TypeScript prinsip ini kembali berlaku penuh — pecah tipe besar jadi
beberapa tipe kecil yang bisa dikomposisi.

## D — Dependency Inversion

Dua pernyataannya:
1. Modul tingkat tinggi tidak boleh bergantung pada modul tingkat rendah;
   keduanya bergantung pada abstraksi.
2. Abstraksi tidak boleh bergantung pada detail; detail bergantung pada
   abstraksi.

Efek praktis: logika bisnis tidak memanggil driver database atau klien HTTP
secara langsung, tapi menerima sesuatu yang memenuhi kontrak. Hasilnya logika
bisnisnya bisa diuji tanpa infrastruktur.

Bentuk yang paling sering ditemui: injeksi dependensi lewat argumen konstruktor
atau argumen fungsi.

Hati-hati: membalik dependensi untuk sesuatu yang hanya punya satu implementasi
dan tidak pernah diuji terpisah hanya menambah lapisan. Lihat bagian
over-engineering di SKILL.md.

## Komposisi di atas pewarisan

Bukan bagian SOLID, tapi selalu muncul bersamanya.

Ada alasan bagus untuk keduanya. Maksud pepatahnya: kalau pikiranmu otomatis
memilih pewarisan, berhenti dan periksa apakah komposisi memodelkan masalahnya
lebih baik.

Pewarisan masuk akal kalau hubungannya benar-benar "adalah sebuah", bukan
"punya sebuah", dan kalau kelas induknya memang perlu berubah bersama anaknya.
