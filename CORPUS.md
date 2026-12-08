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
| Learning Patterns (patterns.dev/book) | gratis resmi, CC BY-NC 4.0 | pola-desain | TERHALANG 2026-12-08 — host patterns.dev tidak bisa diresolusi dari jaringan ini (DNS ENOTFOUND), lewat curl maupun WebFetch. Perlu PDF-nya diunduh manual |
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
