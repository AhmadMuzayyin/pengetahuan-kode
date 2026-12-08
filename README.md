# pengetahuan-kode

Plugin Claude Code yang menyimpan pengetahuan pemrograman sebagai berkas, bukan
sebagai ingatan percakapan. Tujuannya satu: Claude tidak menebak ulang hal yang
sudah pernah benar.

Dua lapisan isi, satu mekanisme pengantar:

| Lapisan | Isi | Tumbuh? |
|---|---|---|
| Skill distilasi | Aturan dari sumber tepercaya, sudah disaring dan ditandai mana yang kedaluwarsa | Tidak — statis sampai didistilasi ulang |
| `learned/` | Teknik yang sudah terbukti benar di pekerjaan nyata | Ya — bertambah tiap temuan dicatat |
| Hook `SessionStart` | Menyuntikkan indeks `learned/` ke awal tiap sesi | — |

## Masalah yang disasar

Model tidak belajar dari pemakaian. Bobotnya tidak berubah apa pun yang terjadi
di sebuah sesi, dan sesi berikutnya mulai dari titik yang sama persis. Yang
terbawa hanya yang tertulis di disk.

Akibatnya tiga hal berulang: pendekatan yang sudah terbukti benar ditebak ulang,
aturan proyek dilanggar karena tidak terbaca, dan sesi habis untuk menemukan
kembali hal yang sudah pernah ditemukan.

Plugin ini menutup ketiganya dengan berkas — dan yang lebih penting, dengan
mekanisme yang memaksa berkas itu terbaca.

## Kenapa hook, bukan deskripsi skill

Skill Claude Code menyala lewat pencocokan deskripsi. Itu tidak andal: pada
sebuah sesi uji, daftar skill yang tampil menyusut jadi satu entri padahal
tujuh belas folder skill utuh di disk.

Hook `SessionStart` tidak punya masalah itu. Ia menyala setiap sesi, termasuk
saat percakapan dipadatkan, dan menyuntikkan indeks `learned/` apa pun yang
terjadi pada daftar skill.

Prinsip yang dipakai di seluruh plugin ini: **yang dipaksa jalan mengalahkan
yang diharapkan menyala.**

## Struktur

    .claude-plugin/plugin.json     manifest
    skills/clean-code/             penamaan, ukuran fungsi, efek samping, code smell
    skills/js-ts/                  JavaScript & TypeScript, koersi, async, desain tipe
    skills/konfigurasi-git/        twelve-factor, env, commit, rebase
    skills/pengetahuan-terbukti/   cara mencatat dan memanggil teknik terbukti
    learned/                       katalog teknik terbukti, satu berkas satu teknik
    hooks/suntik-learned.py        penyuntik indeks di awal sesi
    hooks/catat-pemakaian.py       pencatat tanggal pemakaian teknik
    CORPUS.md                      pemetaan sumber ke skill, beserta yang dikeluarkan

Tiap skill menyimpan aturan padat di `SKILL.md` dan uraian panjang di
`references/`, supaya hanya yang dibutuhkan yang dimuat.

## Pemasangan

Sambungkan skill sebagai symlink, bukan salinan, supaya suntingan langsung
berlaku:

    for s in clean-code js-ts konfigurasi-git pengetahuan-terbukti; do
      ln -s "$PWD/skills/$s" ~/.claude/skills/$s
    done

Daftarkan hook di `~/.claude/settings.json`:

    {
      "hooks": {
        "SessionStart": [
          {
            "hooks": [
              {
                "type": "command",
                "command": "/jalur/absolut/ke/pengetahuan-kode/hooks/suntik-learned.py"
              }
            ]
          }
        ]
      }
    }

Jalur hook harus absolut. Setelah mengubah `settings.json`, jalankan `/hooks`
atau buka sesi baru — pengawas setelan hanya memantau folder yang sudah punya
berkas setelan saat sesi dimulai.

Verifikasi:

    ./hooks/suntik-learned.py | jq -e '.hookSpecificOutput.additionalContext'

Keluaran JSON yang valid berarti hook siap. Hook juga menulis jejak berwaktu ke
`~/.claude/suntik-learned.last` tiap kali menyala, jadi "tidak terjadi apa-apa"
bisa dibedakan dari "tidak menyala".

## Alur pemakaian

**Mencatat teknik baru.** Sebuah temuan masuk `learned/` hanya bila memenuhi
empat syarat di `skills/pengetahuan-terbukti/SKILL.md` — terbukti, bisa dipakai
ulang di luar satu proyek, tebakan wajarnya ternyata salah, dan punya cara
verifikasi yang bisa dijalankan. Tiap berkas wajib memuat bagian "cara
memverifikasi" dan "batas", karena catatan yang usang lebih berbahaya daripada
tidak ada catatan: ia menghentikan pemeriksaan.

**Mencatat pemakaian.** Setelah sebuah teknik dipakai:

    ./hooks/catat-pemakaian.py <slug>

Idempoten per hari, dan menolak slug yang tidak terdaftar. Gunanya jangka
panjang: indeks yang disuntikkan tiap sesi harus tetap pendek. Di sekitar 25-30
entri, suntikan berubah dari berguna jadi bising, dan teknik yang kolom
`dipakai:`-nya masih kosong adalah kandidat hapus.

## Ongkos

Biaya tetap per sesi: empat deskripsi skill, 1.410 karakter, sekitar 352 token.
Isi `SKILL.md` baru dimuat saat skill dipanggil; `references/` baru dimuat saat
dibutuhkan.

Suntikan hook mengikuti panjang indeks `learned/` — tiga entri sekitar 230
token.

Penghematannya bukan dari berkas yang kecil, tapi dari sesi yang tidak habis
untuk menjelajah dan menebak. Itu yang membuat ongkos di atas layak.

## Sumber

Pemetaan lengkap sumber ke skill, termasuk sumber yang **dikeluarkan** beserta
alasannya, ada di `CORPUS.md`.

Ringkasnya: clean-code-javascript (MIT), Google Engineering Practices, Google
TypeScript Style Guide, Airbnb JavaScript Style Guide (MIT), You Don't Know JS
Yet edisi 2 (CC 4.0), The Twelve-Factor App, Pro Git edisi 2
(CC BY-NC-SA 3.0), Conventional Commits 1.0.0, dan katalog code smell Fowler.

Distilasinya bukan ringkasan. Tiga hal ditambahkan yang tidak ada di sumber
mana pun:

- **Aturan populer yang keliru atau kedaluwarsa**, ditandai beserta
  kenyataannya — enam di `clean-code`, termasuk "hindari semua `if`, pakai
  polimorfisme" dan "optimalkan performa kode".
- **Konflik antar sumber**, dengan putusan dan alasannya — tiga di `js-ts`,
  misalnya Airbnb mendukung default export sementara Google melarangnya.
- **Titik di mana aturan proyek mengalahkan sumber**, dicatat eksplisit alih-alih
  dibiarkan bertabrakan diam-diam.

Pola desain sengaja tidak didistilasi. Skill resmi patterns.dev sudah memuat
bagian "When NOT to Use" dan "Tradeoffs", dan repo itu diperbarui aktif, jadi
distilasi di sini akan basi. Alasan lengkapnya di `CORPUS.md`.

## Batas yang diketahui

- **Pertumbuhan tidak otomatis.** Memutuskan sebuah temuan layak dicatat butuh
  penilaian, dan penilaian paling sering gagal justru saat sedang sibuk.
  Mencatat pemakaian bisa diotomatiskan karena hanya perlu menjalankan
  perintah; mencatat teknik baru tidak.
- **Catatan bisa membusuk.** Bagian "cara memverifikasi" yang wajib itu adalah
  penanggulangannya, bukan jaminannya.
- **Indeks akan membengkak.** Tiga entri murah, tiga puluh tidak. Kolom
  `dipakai:` disiapkan untuk pemangkasan itu.
- **Skill statis bisa basi.** Termasuk daftar "aturan yang kedaluwarsa" di
  dalamnya, yang suatu hari akan ikut kedaluwarsa.

## Lisensi

Belum ditetapkan. Prosanya tulisan asli dengan sumber dikreditkan di
`CORPUS.md`; sumber yang dirujuk memegang lisensinya masing-masing.
