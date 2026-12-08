# Riwayat perubahan

Sumber: Pro Git ed. 2, Conventional Commits 1.0.0.

## Aturan emas rebase

Dari Pro Git, dirangkum dalam satu baris:

> Jangan me-rebase commit yang sudah ada di luar repositori kamu dan yang
> mungkin sudah dijadikan dasar kerja orang lain.

Kenapa: rebase membuang commit yang ada dan membuat commit baru yang mirip tapi
berbeda. Kalau commit itu sudah dipush, lalu orang lain menariknya dan bekerja
di atasnya, lalu kamu menulis ulang commit itu dan mempush lagi — kolaborator
harus menggabungkan ulang kerjanya, dan riwayatnya jadi berantakan.

Konsekuensi praktis:
- Rebase bebas dilakukan selama commit-nya **belum** dipush.
- Setelah dipush, pakai merge. Kalau benar-benar harus menulis ulang, itu
  keputusan yang diumumkan ke semua yang terlibat lebih dulu.
- `git push --force` ke branch bersama adalah operasi yang butuh persetujuan,
  bukan kebiasaan.

## Rebase atau merge

Keduanya menghasilkan kode akhir yang sama; yang berbeda adalah riwayatnya.

| | Rebase | Merge |
|---|---|---|
| Riwayat | Linear, mudah dibaca | Menunjukkan percabangan apa adanya |
| Kejujuran | Menyembunyikan bahwa kerja berjalan paralel | Merekam urutan kejadian sebenarnya |
| Aman untuk commit yang sudah dipush | Tidak | Ya |
| Konflik | Diselesaikan per commit, bisa berulang | Diselesaikan sekali |

Pilihan praktis: rebase untuk membereskan kerja lokal sebelum dibagikan, merge
untuk memasukkan kerja yang sudah dibagikan.

## Satu commit satu maksud

Satu commit mengerjakan satu perubahan yang bisa dijelaskan dalam satu kalimat
tanpa kata "dan".

Yang tidak boleh dicampur dalam satu commit:
- perubahan format besar dengan perubahan fungsional — diff jadi mustahil
  dibaca, dan merge serta rollback jadi rumit;
- refactor dengan perubahan perilaku — kalau ada bug, tidak ketahuan yang mana
  penyebabnya;
- perubahan beberapa fitur yang tidak berhubungan.

Kalau mau memformat ulang seluruh file, kirim satu commit berisi format saja,
lalu commit berikutnya berisi perubahan fungsionalnya.

## Conventional Commits

Format:

```
<tipe>[(scope) opsional]: <deskripsi>

[body opsional]

[footer opsional]
```

Dua tipe yang punya arti di Semantic Versioning:
- `feat` — fitur baru, berkorelasi dengan MINOR
- `fix` — perbaikan bug, berkorelasi dengan PATCH

Perubahan yang memutus kompatibilitas: tambahkan `!` setelah tipe atau scope,
atau footer `BREAKING CHANGE:`. Berkorelasi dengan MAJOR, dan boleh menyertai
tipe apa pun.

Tipe lain yang umum dipakai, tanpa efek pada versi: `build`, `chore`, `ci`,
`docs`, `style`, `refactor`, `perf`, `test`.

Scope ditulis dalam tanda kurung untuk memberi konteks:
`feat(gudang): tambah setor kas`.

## Aturan khusus user ini

Dari `CLAUDE.md`, mengikat dan menggantikan kebiasaan umum:

**Pesan commit selalu bahasa Indonesia formal.** Diberikan setiap selesai satu
update, dalam bentuk siap dipakai.

**Memberi pesan bukan berarti commit.** `git commit` dijalankan hanya kalau
user meminta.

**Remote GitHub tidak boleh disentuh.** Tanpa `git push`, tanpa membuka atau
mengubah pull request, tanpa komentar issue atau PR, tanpa perintah `gh` yang
menulis. Git lokal boleh bila diminta. Kalau PR dibutuhkan, serahkan teks
deskripsinya; user yang membuka sendiri.

**Tanpa anotasi penjelasan.** Aturan "jangan tulis komentar penjelasan" berlaku
juga untuk pesan commit — tulis apa yang berubah, bukan esai tentang kenapa
tiap baris ditulis begitu.

## File yang tidak boleh di-commit

`.env`, `credentials.json`, `settings.local.json`, keystore, kunci privat, dan
file sejenis. Kalau user memintanya secara khusus, peringatkan dulu sebelum
melakukannya.

Rahasia build disimpan di luar repo — untuk user ini di
`~/Documents/identities` — dan salinan di repo hanya salinan dari situ.

## Branch

Jangan commit langsung ke branch default. Kalau sedang berada di sana dan ada
kerja yang harus di-commit, buat branch dulu.

Nama branch menyebutkan maksudnya, bukan nomor tiket saja:
`feat/split-view-workspace` lebih berguna daripada `fix/1234`.
