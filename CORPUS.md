# Korpus

Pemetaan sumber terverifikasi (2026-12-08) ke skill tujuan. Status: empat skill
selesai didistilasi 2026-12-08.

| Sumber | Lisensi | Skill tujuan | Status |
|---|---|---|---|
| clean-code-javascript (github.com/ryanmcdermott/clean-code-javascript) | MIT | clean-code | selesai 2026-12-08 |
| Google eng-practices (github.com/google/eng-practices) | CC, cek repo | clean-code | selesai 2026-12-08 |
| Refactoring Guru — katalog & smells (refactoring.guru/catalog) | tidak open, rujukan saja | clean-code | selesai 2026-12-08 |
| You Don't Know JS Yet ed. 2 (github.com/getify/You-Dont-Know-JS, branch 2nd-ed) | CC 4.0 | js-ts | sebagian 2026-12-08 — Types & Grammar dipakai; buku Sync & Async masih kosong di repo |
| Eloquent JavaScript ed. 4 (eloquentjavascript.net) | CC BY-NC | js-ts | tidak dipakai — buku ajar, kepadatan aturan rendah; tidak menambah aturan di luar sumber lain |
| TypeScript Handbook (typescriptlang.org/docs/handbook/intro) | Microsoft | js-ts | belum — opsi tsconfig sudah tercakup lewat Google TS Style Guide |
| Google TypeScript Style Guide (google.github.io/styleguide/tsguide.html) | Google | js-ts | selesai 2026-12-08 |
| Airbnb JavaScript Style Guide (github.com/airbnb/javascript) | MIT | js-ts | selesai 2026-12-08 — aturan format (±40% isinya) sengaja dilewati, diserahkan ke Prettier/ESLint |
| Learning Patterns (patterns.dev) | konten resminya kini terbit sebagai skill, MIT | — | TIDAK DIDISTILASI 2026-12-08 — digantikan skill resmi dari PatternsDev/skills; lihat bagian "Pola desain" di bawah |
| The Twelve-Factor App (12factor.net) | — | konfigurasi-git | selesai 2026-12-08 — 12 halaman faktor diambil langsung |
| Pro Git ed. 2 (git-scm.com/book/en/v2) | CC BY-NC-SA 3.0 | konfigurasi-git | sebagian 2026-12-08 — aturan emas rebase diambil dari sumber asc; sisanya buku rujukan mekanis, bukan sumber aturan |

Dikeluarkan:
- TypeScript Deep Dive (github.com/basarat/typescript-book) — status lisensi
  bertentangan antar sumber, tidak dipakai sampai jelas.

Tidak dipakai sebagai sumber pengetahuan pemrograman:
- Folder Drive "PDF-Free-eBook" (Onno W. Purbo) — temanya AI/LLM/RAG, bukan
  rekayasa perangkat lunak. Empat berkasnya relevan untuk METODE membangun
  plugin ini, bukan untuk isinya: Konversi PDF ke Corpus siap upload ke RAG LLM,
  Membuat Corpus untuk RAG, JSON Mastery (Structured Outputs & JSON Schema), dan
  Teknik Membangun Knowledge Graph dan Knowledge Tree.

Tambahan sumber dipakai (2026-12-08):
- Conventional Commits 1.0.0 (conventionalcommits.org) — konfigurasi-git, selesai.
- refactoring.guru katalog design pattern — hanya nama dan klasifikasi 22 pola
  GoF (istilah publik); prosanya tidak open, jadi tidak dikutip.

Skill pengetahuan-terbukti tidak memakai sumber luar. Isi awal learned/ berasal
dari audit memori 2026-12-08, digeneralisasi dari tiga memori proyek mesem.

## Pola desain: dipasang, tidak didistilasi

Keputusan 2026-12-08: skill `pola-desain` DIHAPUS dari plugin ini, dan katalog
pola diambil dari skill resmi patterns.dev di `github.com/PatternsDev/skills`
(58 skill, tiap berkas mendeklarasikan `license: MIT` di frontmatter-nya;
repo-nya sendiri tidak memuat berkas LICENSE).

Alasan tidak didistilasi ulang:
- Tiap skill di sana sudah punya bagian "When NOT to Use" dan "Tradeoffs" —
  persis lapisan yang hendak ditambahkan di sini.
- Frontmatter-nya memakai `paths:` (`**/*.ts`, `**/*.tsx`), jadi terpicu per
  jenis berkas dan tidak membebani tiap sesi.
- Repo itu diperbarui aktif, sehingga distilasi di sini akan basi.
- Penjaga over-engineering sudah ada di `skills/clean-code/SKILL.md` bagian
  "Over-engineering" dan `skills/clean-code/references/solid.md`.

Sepuluh skill yang relevan untuk stack ini (Node/TypeScript, SvelteKit,
Flutter) — 29 skill React dan Vue serta 19 skill web-performance tidak dipasang:

singleton-pattern, observer-pattern, proxy-pattern, module-pattern,
factory-pattern, mediator-pattern, command-pattern, mixin-pattern,
prototype-pattern, flyweight-pattern

Pemasangan per nama:

    npx skills add PatternsDev/skills --skill <nama>

## Pemasangan (2026-12-08)

Empat skill disambungkan ke `~/.claude/skills/` sebagai symlink, jadi mengedit
berkas di folder ini langsung berlaku tanpa pemasangan ulang:

    clean-code  js-ts  konfigurasi-git  pengetahuan-terbukti

Hook `SessionStart` di `~/.claude/settings.json` menjalankan
`hooks/suntik-learned.py`, yang menyuntikkan indeks `learned/` di awal tiap
sesi.

Versi pertama hook ini adalah skrip sh yang mencetak teks biasa ke stdout, dan
TIDAK bekerja. SessionStart hanya menyuntikkan konteks bila hook mengeluarkan
JSON berisi `hookSpecificOutput.hookEventName` dan
`hookSpecificOutput.additionalContext`; stdout biasa hanya tampil di transkrip. Tanpa hook ini, skill `pengetahuan-terbukti` bergantung pada pemicu
deskripsi yang lemah justru saat paling dibutuhkan.

Salinan `settings.json` sebelum hook ditambahkan ada di
`~/.claude/backups/memory-cleanup-20261208/settings.json.sebelum-hook`.

## Pola desain: terpasang (2026-12-08)

Repo `PatternsDev/skills` di-clone ke `~/Documents/patterns-dev-skills`, dan
sepuluh skill pola desainnya disambungkan ke `~/.claude/skills/` sebagai
symlink. Memperbaruinya cukup `git -C ~/Documents/patterns-dev-skills pull`.

Terpasang: singleton, observer, proxy, module, factory, mediator, command,
mixin, prototype, flyweight — semuanya `license: MIT` di frontmatter, diperiksa
satu per satu sebelum dipasang.

Ongkos deskripsi skill setelah pemasangan: 15 skill, 3.711 karakter
(~927 token per sesi).

## Pelacakan pemakaian teknik (2026-12-08)

Tiap berkas `learned/` punya bidang `dipakai:` di frontmatter, berisi daftar
tanggal. Pencatatnya `hooks/catat-pemakaian.py <slug>`: idempoten per hari,
menolak slug yang tidak terdaftar dengan exit 1.

Alasannya: menulis catatan baru butuh penilaian, dan penilaian itu paling sering
gagal justru saat sedang sibuk. Mencatat pemakaian hanya butuh menjalankan
perintah, jadi tingkat gagalnya jauh lebih kecil. Teks hook dan `CLAUDE.md`
sama-sama menyebut ini sebagai perintah, bukan pertimbangan.

Gunanya jangka panjang: indeks yang disuntikkan tiap sesi harus tetap pendek.
Di sekitar 25-30 entri suntikan berubah dari berguna jadi bising. Teknik yang
`dipakai:`-nya masih kosong setelah beberapa bulan adalah kandidat hapus.

## Pemicu alur kerja global (2026-12-08)

Lima skill mattpocock didaftarkan di `~/.claude/CLAUDE.md` bagian "Alur kerja
yang dipanggil, bukan ditebak": `diagnosing-bugs`, `code-review`, `pr`,
`writing-for-agents`, `retro`.

Dari 37 skill yang tersedia, hanya lima ini yang dipilih. `tdd`, `prototype`,
dan `implement-spec` sengaja dilewati: ketiganya prosedur yang bersaing untuk
satu tugas, jadi mendaftarkan semuanya membuat pemilihan jadi acak.

Bukti yang mendasari: `~/.claude/state/skill-runs.jsonl` mencatat 4 pemanggilan
skill sepanjang sejarah mesin ini, dan tidak satu pun dari mattpocock. Isi yang
bagus tanpa pemicu nilainya nol. Hook `SessionStart` menyala 100%; pemicu lewat
deskripsi tidak - pada sesi 2026-12-08 daftar skill sempat menampilkan satu
entri saja padahal 17 folder skill utuh di disk.

Dua baris lain di bagian itu: perintah `catat-pemakaian.py` setelah memakai
teknik `learned/`, dan instruksi menjalankan `tokeneconomizer:toolprune` lebih
dulu bila sebuah tool yang dibutuhkan tidak ada.

`CLAUDE.md` naik dari 4,2K ke 5,2K. Salinan sebelum perubahan ada di
`~/.claude/backups/memory-cleanup-20261208/CLAUDE.md.sebelum-pemicu`.

## Tautan silang antar skill (2026-12-08)

`clean-code`, `js-ts`, dan `pengetahuan-terbukti` masing-masing menutup dengan
bagian "Lihat juga" yang merujuk skill terpasang **lewat nama saja**.

Path instalasi mattpocock mengandung nomor versi
(`plugins/cache/claude-plugins-official/mattpocock-skills/1.3.1/skills/...`),
jadi rujukan berbasis path akan pecah saat plugin diperbarui. Pola `nama saja`
mengikuti `related_skills:` yang dipakai skill patterns.dev.

Belum dikerjakan: empat skill di plugin ini ditulis sebelum
`mattpocock-skills:writing-for-agents` diperiksa, padahal skill itu persis
tentang menulis dokumen untuk agen. Distilasi sumber berikutnya membaca itu
lebih dulu.

## TokenEconomizer: hasil ukur (2026-12-08)

Ongkos dan hematnya diukur, bukan diperkirakan. `te toolprune measure` di
`/home/dev`:

    prompt_tokens_full   41.500
    prompt_tokens_lean   35.338
    saved_per_request     6.162   (15%)

419 tool dipangkas di sana, jadi ~15 token per tool - bukan 150-250 seperti
dugaan awal. Sebabnya sebagian besar `mcp__rea__*` sudah *deferred* oleh
harness, sehingga yang dihemat hanya namanya, bukan skema penuhnya.

Perbandingan: lapisan pengetahuan ini menambah ~600 token per sesi (352 token
deskripsi empat skill, ~250 token dari `CLAUDE.md`). TokenEconomizer membuang
sekitar 10x dari itu.

Status tiga mekanismenya:

| Mekanisme | Hasil |
|---|---|
| toolprune | bekerja - 419 di /home/dev, 503 di washtifylaundry, 342 di mesem, 103 di barokahnet |
| microskills | 0 fakta di 19 repo yang dilacak, meski sudah belajar dari beberapa sesi |
| loopguard | envelope terukur, tapi 0 redirect dan 0 peringatan macet |

Lima belas repo lain nol pemangkasan. Akar masalahnya bukan jumlah sesi
(ambangnya 2, dan beberapa sudah 3) tapi katalog tool yang belum pernah
direkam - tanpa itu TE tidak tahu tool apa yang selalu dimuat, jadi tidak bisa
menyusun usulan.

`te --host claude toolprune refresh-catalog` dijalankan 2026-12-08: 323 tool
terekam ke `~/.tokeneconomizer/hosts/claude/catalog.json`. Berkas itu
host-level, satu untuk semua repo, jadi cukup sekali. Usulannya terbentuk pada
sesi berikutnya di tiap folder, dan `toolprune=auto` menerapkannya sendiri.

Batas katalog itu: direkam dari sesi di `/home/dev`. Proyek yang memuat MCP
server berbeda butuh refresh dari folder itu sendiri.

`microskills` tidak bisa dibuat global - per repo adalah desainnya. Fungsinya
sudah digantikan `learned/`, yang lintas proyek sejak awal.
