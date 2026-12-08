# Code smell dan tindakannya

Smell bukan bug. Smell adalah tanda yang layak diperiksa — kadang jawabannya
"biarkan". Nama-nama di bawah memakai istilah umum dari katalog refactoring
Fowler; deskripsi dan tindakannya ditulis untuk konteks JavaScript/TypeScript.

## Kode yang membengkak

| Smell | Tanda | Tindakan |
|---|---|---|
| Fungsi panjang | Satu fungsi mengerjakan beberapa tahap berurutan; butuh scroll | Ekstrak tiap tahap jadi fungsi bernama |
| Kelas besar | Banyak field dan method yang tidak saling pakai | Pecah menurut kelompok field yang dipakai bersama |
| Daftar parameter panjang | Lebih dari tiga, atau ada boolean flag | Bungkus jadi objek bernama, atau pecah fungsinya |
| Primitive obsession | `string` dan `number` mentah untuk konsep yang punya aturan sendiri: uang, id, nomor telepon, tanggal | Buat tipe atau objek kecil yang memegang aturannya |
| Gumpalan data | Kelompok field yang selalu muncul bersama di banyak tempat | Jadikan satu objek |

## Penyalahgunaan objek

| Smell | Tanda | Tindakan |
|---|---|---|
| Pernyataan switch berulang | `switch` atau rantai `if` atas tipe yang sama muncul di beberapa tempat | Satukan ke satu tempat; pertimbangkan polimorfisme **hanya** kalau cabangnya memang tersebar dan tumbuh |
| Field sementara | Field yang hanya terisi pada kondisi tertentu | Pindahkan ke parameter atau objek terpisah |
| Penolakan warisan | Subclass memakai sedikit saja warisannya, atau menimpa untuk menonaktifkan | Ganti pewarisan dengan komposisi |

## Yang menghambat perubahan

| Smell | Tanda | Tindakan |
|---|---|---|
| Shotgun surgery | Satu perubahan kecil memaksa menyentuh banyak file | Kumpulkan yang berubah bersamaan ke satu tempat |
| Perubahan paralel | Dua modul selalu diubah bersamaan | Satukan, atau buat kontrak eksplisit di antaranya |
| Hierarki pewarisan sejajar | Menambah satu subclass memaksa menambah subclass di hierarki lain | Hilangkan salah satu hierarki |

## Yang bisa dibuang

| Smell | Tanda | Tindakan |
|---|---|---|
| Kode mati | Tidak dipanggil dari mana pun | Hapus; riwayat git yang menyimpan |
| Kode spekulatif | Parameter, opsi, atau titik ekstensi tanpa pemakai | Hapus sampai pemakainya ada |
| Komentar sebagai deodoran | Komentar panjang menjelaskan kode yang berbelit | Sederhanakan kodenya, lalu hapus komentarnya |
| Kelas atau fungsi pengganggu | Lapisan yang hanya meneruskan panggilan | Hapus lapisannya |
| Duplikasi | Logika sama di beberapa tempat | Satukan — tapi hanya kalau keduanya akan selalu berubah bersamaan karena alasan yang sama |

## Keterikatan antar bagian

| Smell | Tanda | Tindakan |
|---|---|---|
| Feature envy | Fungsi lebih banyak memakai data objek lain daripada datanya sendiri | Pindahkan fungsinya ke objek yang datanya dipakai |
| Keintiman tak wajar | Satu modul mengakses bagian dalam modul lain | Perjelas kontraknya; sembunyikan sisanya |
| Rantai pesan | `a.b().c().d().e()` | Minta langsung apa yang dibutuhkan |
| Perantara | Kelas yang hampir seluruh methodnya meneruskan ke objek lain | Bicara langsung ke objek tujuan |

## Cara memakai daftar ini

1. Smell adalah pertanyaan, bukan perintah. Tanyakan apakah memperbaikinya
   menurunkan kompleksitas untuk pembaca.
2. Satu smell saja biasanya tidak cukup jadi alasan refactor. Beberapa smell
   menumpuk di satu tempat baru sinyal kuat.
3. Jangan refactor dan mengubah perilaku dalam satu perubahan. Pisahkan,
   supaya bisa dibaca dan dibatalkan sendiri-sendiri.
