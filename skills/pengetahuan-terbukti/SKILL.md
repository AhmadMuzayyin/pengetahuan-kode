---
name: pengetahuan-terbukti
description: Catat dan panggil kembali teknik yang SUDAH terbukti benar, supaya tidak ditebak ulang di sesi atau proyek lain. Pakai saat sebuah pendekatan baru terbukti berhasil, saat user mengoreksi cara kerja, saat hendak merancang pendekatan untuk masalah yang terasa pernah diselesaikan, dan saat hendak menjawab "biasanya begini" tanpa bukti — periksa catatan dulu sebelum menebak.
---

# Pengetahuan terbukti

Isi folder `learned/` di akar plugin ini. Satu berkas satu teknik.

## Kenapa ada

Memori Claude Code bersifat **per proyek**. Teknik yang terbukti benar di satu
proyek tidak terbawa ke proyek lain, jadi masalah yang sama diselesaikan dari
nol berkali-kali — dan tiap kali dengan menebak.

`learned/` ada di dalam plugin, bukan di dalam proyek. Jadi isinya terbaca dari
proyek mana pun.

## Periksa dulu, baru rancang

Urutan ini yang membuat mekanismenya berguna. Dibalik, folder `learned/` hanya
jadi arsip mati.

1. Sebelum merancang pendekatan untuk masalah yang terasa pernah ditemui, baca
   indeks `learned/README.md`.
2. Kalau ada yang cocok, baca berkasnya dan **jalankan bagian "cara
   memverifikasi"** sebelum memakainya. Catatan bisa usang; yang tidak usang
   adalah cara mengujinya.
3. Kalau tidak ada yang cocok, kerjakan seperti biasa — lalu pertimbangkan
   mencatatnya.

Pemicu paling penting: saat hendak menulis atau mengucapkan **"biasanya
begini"** tanpa bisa menunjuk buktinya. Itu tebakan yang menyamar jadi
pengalaman. Berhenti, periksa `learned/`.

## Kapan sebuah temuan layak dicatat

Keempat syarat harus terpenuhi. Kalau satu saja gagal, jangan dicatat —
`learned/` yang penuh catatan lemah sama tidak bergunanya dengan yang kosong.

1. **Terbukti, bukan diyakini.** Ada hasil nyata: tes lulus, perbandingan
   cocok, bug berhenti muncul, user mengonfirmasi. Bukan "sepertinya lebih
   baik".
2. **Bisa dipakai lagi di konteks lain.** Kalau cuma berlaku untuk satu tabel
   di satu service, itu memori proyek, bukan ini.
3. **Tidak bisa dibaca ulang dari kode.** Kalau jawabannya ada di repo dan bisa
   ditemukan dengan grep, jangan dicatat — cari saja nanti.
4. **Pernah salah ditebak.** Nilai tertinggi ada pada hal yang terlihat jelas
   tapi ternyata salah. Hal yang memang sudah jelas tidak perlu dicatat.

## Bentuk catatan

Satu berkas `learned/<slug>.md`:

```markdown
---
name: <slug>
ringkas: <satu baris, dipakai di indeks>
tanggal: <YYYY-MM-DD>
asal: <proyek atau situasi asalnya, satu frasa>
---

## Teknik
<apa yang dilakukan, imperatif, tanpa cerita>

## Kenapa tebakan yang wajar justru salah
<pendekatan yang terlihat benar, dan kenapa gagal>

## Cara memverifikasi
<langkah konkret untuk membuktikan ini masih berlaku>

## Batas
<kapan teknik ini TIDAK berlaku>
```

Bagian **"cara memverifikasi"** yang membedakan catatan ini dari opini.
Tanpa itu, catatan hanya memindahkan tebakan ke masa depan.

Bagian **"batas"** mencegah teknik dipakai di tempat yang salah. Teknik tanpa
batas yang tertulis akan diterapkan buta.

Setelah menulis berkasnya, tambahkan satu baris di `learned/README.md`.

## Bedanya dengan memori proyek

| | Memori proyek (`projects/*/memory/`) | `learned/` |
|---|---|---|
| Isi | Keputusan dan konteks proyek ini | Teknik yang bisa dipakai di proyek lain |
| Contoh | "Perangkat gudang digabung ke retail" | "Buktikan rewrite setara dengan harness pembanding" |
| Jangkauan | Satu proyek | Semua proyek |
| Detail proyek | Wajib ada | **Dibuang** — tulis tekniknya tanpa nama tabel atau service |

Satu temuan bisa menghasilkan dua catatan: instansinya di memori proyek,
tekniknya di sini — ditulis tanpa detail proyek supaya tidak ikut usang ketika
proyeknya berubah.

## Aturan yang berlaku di semua proyek naik ke CLAUDE.md

Kalau yang ditemukan bukan teknik tapi **aturan kerja** — cara user ingin
dilayani, hal yang tidak boleh disentuh — tempatnya bukan di sini dan bukan di
memori proyek, tapi di `~/.claude/CLAUDE.md`.

Alasannya ketahuan dari audit 2026-12-08: aturan "jangan tulis komentar di
kode" tersimpan di `CLAUDE.md` **dan** di dua memori proyek sekaligus — dibayar
tiga kali, dipakai sekali. Dan aturan "jangan sentuh remote GitHub" hanya ada
di satu proyek, padahal berlaku di semuanya; di proyek lain aturannya tidak
terbaca sama sekali.

Uji cepat: kalau aturan ini akan tetap benar di proyek yang belum dibuat,
tempatnya `CLAUDE.md`.

## Saat catatan ternyata salah

Hapus, jangan tumpuk. Catatan yang salah lebih berbahaya daripada tidak ada
catatan, karena ia menghentikan pemeriksaan.

Kalau sebuah teknik ternyata punya batas yang belum tertulis, tambahkan ke
bagian "batas" — jangan buat berkas baru yang membantahnya.

## Indeks

`learned/README.md` — satu baris per teknik. Inilah yang dibaca lebih dulu.

## Mencatat pemakaian

Tiap berkas punya baris `dipakai:` di frontmatter. Setelah sebuah teknik
dipakai, jalankan:

```
~/Documents/pengetahuan-kode/hooks/catat-pemakaian.py <slug>
```

Idempoten per hari, dan menolak slug yang tidak ada. Gunanya: setelah beberapa
bulan, teknik yang `dipakai:`-nya masih kosong adalah kandidat hapus — indeks
yang disuntikkan tiap sesi harus tetap pendek.

## Momen yang paling sering terlewat

Dua skill terpasang yang berakhir tepat di titik sebuah teknik terbukti:

- `mattpocock-skills:retro` — retrospektif akhir sesi. Pemicu terbaik untuk
  menulis catatan baru, karena buktinya masih segar.
- `mattpocock-skills:diagnosing-bugs` — berakhir dengan akar masalah yang sudah
  terbukti, bukan dugaan. Itu definisi kandidat catatan.
