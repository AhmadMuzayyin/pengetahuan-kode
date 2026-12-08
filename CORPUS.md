# Korpus

Pemetaan sumber terverifikasi (2026-12-08) ke skill tujuan. Status: BELUM ADA
yang didistilasi.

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
