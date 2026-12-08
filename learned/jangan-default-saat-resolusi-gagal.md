---
name: jangan-default-saat-resolusi-gagal
ringkas: Kalau resolusi sasaran gagal, laporkan sebagai error yang terlihat — jangan jatuh ke nilai default
tanggal: 2026-12-05
asal: perintah isolir terkirim ke perangkat pusat alih-alih perangkat pemilik
dipakai:
---

## Teknik

Fungsi yang menentukan **ke mana** sebuah perintah dikirim — router, tenant,
akun, antrian, shard — tidak boleh punya nilai default saat resolusinya gagal.

Telusuri rantai kepemilikan sampai sasaran ditemukan. Kalau tidak ditemukan,
lempar error yang terlihat operator. Jangan pilih sasaran lain.

Semua jalur yang mengirim perintah ke sasaran luar harus memakai resolver yang
sama — satu fungsi, bukan logika yang diulang per fitur.

## Kenapa tebakan yang wajar justru salah

Tebakan wajarnya: beri default yang "aman" supaya alurnya tidak pernah
berhenti. Terasa lebih tangguh.

Yang sebenarnya terjadi: perintah tetap dieksekusi, tapi pada sasaran yang
salah, dan **tanpa ada yang tahu**. Dalam kasus asalnya, perintah pemutusan
layanan terkirim ke perangkat terpusat untuk ratusan pelanggan yang sebenarnya
milik pihak lain. Error yang gagal mengirim akan ketahuan dalam hitungan menit;
kesalahan sasaran yang berhasil dieksekusi bisa tidak ketahuan berbulan-bulan.

Default yang aman hanya aman kalau tindakannya tidak punya efek. Begitu
tindakannya mengubah sesuatu di luar, default berubah jadi kesalahan yang
diam.

## Cara memverifikasi

Cari nilai default pada fungsi resolusi: parameter berdefault, `??`, `||`, atau
cabang `else` yang memilih sasaran. Lalu putus rantainya sengaja pada satu data
uji dan jalankan alurnya. Yang benar: alurnya berhenti dengan error yang bisa
dibaca. Yang salah: alurnya selesai dan menyentuh sasaran lain.

Periksa juga apakah ada lebih dari satu tempat yang memutuskan sasaran. Kalau
ada, salah satunya pasti ketinggalan saat diperbaiki.

## Batas

- Berlaku untuk resolusi **sasaran tindakan**. Untuk nilai tampilan atau
  pengaturan non-destruktif, default justru wajar.
- Kalau sasaran memang boleh tidak ada, itu harus jadi state eksplisit di
  model data ("belum ditugaskan"), bukan default implisit di dalam fungsi.
- Setiap penulisan data yang mengubah rantai kepemilikan harus membatalkan
  cache resolusinya, kalau ada.
