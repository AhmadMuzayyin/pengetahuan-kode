---
name: js-ts
description: Aturan khusus JavaScript dan TypeScript — deklarasi variabel, modul dan ekspor, koersi dan perbandingan, async serta penanganan error, desain tipe, any vs unknown, assertion, dan opsi strict. Pakai saat menulis atau mengubah file .js, .mjs, .ts, .jsx, .tsx, saat memilih bentuk tipe untuk data baru, atau saat menyiapkan tsconfig dan konfigurasi linter.
---

# JavaScript dan TypeScript

Sumber: Google TypeScript Style Guide, Airbnb JavaScript Style Guide (MIT),
You Don't Know JS Yet ed. 2 (CC). Ketiga sumber **saling bertentangan** di tiga
titik — putusannya ada di bagian "Konflik antar sumber" di bawah, lengkap dengan
alasannya.

## Yang bukan tugas skill ini

Format diserahkan ke alat, bukan ke ingatan: indentasi, tanda kutip, koma di
akhir, titik koma, panjang baris, posisi kurung kurawal, spasi di tanda tangan
fungsi.

Sekitar 40% isi panduan gaya Airbnb adalah aturan format seperti itu. Semuanya
bisa ditegakkan Prettier dan ESLint secara otomatis, jadi tidak ada gunanya
disimpan sebagai pengetahuan. Pasang alatnya, lalu jangan pernah berdebat soal
format lagi.

Yang disimpan di sini hanya aturan yang **mengubah arti program** atau yang
tidak bisa ditangkap alat.

## Aturan keras JavaScript

1. **`const` untuk semuanya; `let` kalau memang harus diubah; `var` tidak
   pernah.** `const` dan `let` ber-scope blok, `var` ber-scope fungsi.
2. **Satu deklarasi per variabel.**
3. **Jangan ubah dan jangan assign ulang parameter.** Mengubah objek milik
   pemanggil menimbulkan bug di tempat lain.
4. **Default parameter ditaruh terakhir**, dan jangan beri efek samping di
   dalamnya.
5. **Jangan `arguments`** — pakai rest `...`. Dan jangan pernah menamai
   parameter `arguments`.
6. **Jangan `eval()`, jangan konstruktor `Function`, jangan `with`.**
7. **Jangan ubah objek bawaan**, termasuk menambah method ke prototype.
8. **Jangan `export let`.** Binding yang bisa berubah membuat alur mustahil
   dilacak, terutama lewat re-export. Kalau butuh nilai yang berubah, ekspor
   fungsi getter.
9. **Spread `...` daripada `Object.assign`** untuk menyalin objek.
10. **`new Error()`, dan hanya lempar `Error`.** Melempar string atau angka
    membuat stack trace tidak terisi.
11. **Jangan ada variabel tak terpakai**, dan definisikan sebelum dipakai.
12. **Modul ES (`import`/`export`)**, bukan `require`, bukan `namespace`.

## Aturan keras TypeScript

1. **Hanya named export. Tidak ada default export.** Lihat konflik #2.
2. **Minimalkan permukaan ekspor.** TypeScript tidak bisa membatasi visibilitas
   simbol yang diekspor, jadi ekspor hanya yang benar-benar dipakai dari luar
   modul. Tipe yang muncul di API publik harus diekspor juga.
3. **Hindari `any`.** `any` adalah supertipe sekaligus subtipe dari segalanya
   dan mengizinkan akses properti apa pun — ia menutupi kesalahan serius dan
   membatalkan guna tipe statis. Tiga jalan keluar, berurutan: beri tipe yang
   lebih spesifik, pakai `unknown`, atau bungkam peringatannya dan tulis
   alasannya.
4. **`unknown` menggantikan `any`** untuk "tipenya belum diketahui". `unknown`
   tidak mengizinkan akses properti sembarangan; persempit dengan type guard.
5. **Assertion (`x as T`) dan non-null (`y!`) itu tidak aman.** Keduanya hanya
   membungkam compiler tanpa menambah pemeriksaan runtime, jadi program bisa
   crash. Jangan dipakai tanpa alasan yang jelas; yang benar adalah menulis
   pemeriksaan runtime-nya.
6. **Tipe primitif huruf kecil:** `string`, `number`, `boolean`. Jangan
   `String`, `Number`, `Boolean`, dan jangan pernah memanggilnya dengan `new`.
7. **`interface` untuk bentuk objek**, bukan alias tipe literal. Alias tetap
   dipakai untuk union, tuple, dan primitif bernama.
8. **Tipe inferensi dibiarkan** untuk yang sepele. Anotasi wajib hanya di API
   yang diekspor. Jangan tulis `const nama: string = "Budi"`.
9. **Jangan `const enum`**, jangan `namespace`, jangan `debugger`.
10. **Gunakan tipe struktural.** Saat membuat objek yang memenuhi sebuah
    interface, tulis tipenya di deklarasi — bukan diserahkan ke inferensi.
    Dengan begitu error muncul di tempat objeknya dibuat, bukan di tempat
    dipakai.

## Konflik antar sumber

Tiga titik di mana sumber-sumber ini bertentangan terbuka. Putusan plus
alasannya, supaya tidak dibahas ulang tiap kali.

### 1. `===` atau `==`

- **Google + Airbnb:** selalu `===`. `==` memicu koersi yang rawan salah.
- **You Don't Know JS Yet:** penulisnya secara terbuka membela `==`, dan
  menyebut dirinya mungkin satu-satunya yang melakukannya. Argumennya teknis
  dan benar: `==` juga memeriksa tipe; kalau tipe kedua operan sama, `==`
  berperilaku **identik** dengan `===`. Bedanya hanya saat tipenya beda — `==`
  mengizinkan koersi, cenderung ke pembandingan numerik.

**Putusan: pakai `===`.** Argumen YDKJS benar secara teknis tapi kalah secara
praktis: aturannya hanya aman bagi pembaca yang sudah memahami tabel koersi,
dan basis kode dibaca orang yang belum. Satu pengecualian yang diizinkan Google
dan dipakai di sini: **`== null` boleh**, karena sekaligus mencakup `null` dan
`undefined`.

### 2. Default export

- **Airbnb:** di modul dengan satu ekspor, utamakan default export.
- **Google:** jangan pernah default export.

**Putusan: ikut Google.** Alasannya mekanis, bukan selera: default export tidak
punya nama kanonik, sehingga nama yang sama bisa diimpor berbeda-beda di tiap
file. Lebih buruk, salah tulis nama pada named import akan **error**
(`TS2614`), sedangkan pada default import akan **lolos diam-diam** dengan
mengikat nilai yang salah — bug yang sulit dilacak.

### 3. Deklarasi fungsi atau ekspresi fungsi

- **Airbnb:** pakai named function expression, jangan function declaration.
- **Google:** utamakan function declaration untuk fungsi bernama, dan jangan
  pakai function expression.

**Putusan: ikut Google** — `function namaFungsi() {}`. Alasan Airbnb dulu soal
hoisting yang membingungkan; sekarang aturan linter `no-use-before-define`
sudah menutup masalah itu, jadi tinggal memilih bentuk yang lebih ringkas.
Fungsi anonim sebagai callback tetap pakai arrow function.

## Koersi: lima yang wajib diingat

Koersi tidak bisa dihindari di JavaScript — `if (x)` sudah koersi. Yang penting
tahu di mana ia menggigit. Rinciannya di `references/tipe-koersi.md`.

1. **Default parameter hanya mengisi `undefined`.** `''`, `0`, `false`, `null`,
   dan `NaN` lolos.
2. **`??` berbeda dari `||`.** `??` hanya berganti pada `null` dan `undefined`;
   `||` berganti pada semua nilai falsy. Untuk angka dan string yang boleh
   bernilai `0` atau `''`, `||` adalah bug.
3. **Nilai enum jangan dikoersi ke boolean.** Nilai enum pertama bernilai `0`,
   jadi falsy, sementara sisanya truthy — hampir selalu bukan yang dimaksud.
   Bandingkan eksplisit dengan operator.
4. **Boolean shortcut boleh untuk boolean**, tapi untuk string dan angka tulis
   perbandingan eksplisit: `if (daftar.length > 0)`, bukan `if (daftar.length)`.
5. **Koersi eksplisit pakai `String()`, `Boolean()`, `Number()` tanpa `new`**,
   atau `!!`. Jangan konstruktor wrapper.

## Async dan error

Catatan sumber: buku Sync & Async di YDKJS edisi 2 **belum ditulis** (berkasnya
masih bertanda TODO). Aturan di bawah bersumber dari Google TypeScript Style
Guide untuk bagian error, dan dari praktik mapan untuk sisanya — bukan dari
salah satu dari tiga sumber di atas. Rinciannya di `references/async.md`.

1. **Jangan telan rejeksi.** Promise tanpa penanganan sama buruknya dengan
   `catch` kosong.
2. **Blok `try` sedekat mungkin ke baris yang bisa gagal.** Pindahkan baris
   yang tidak mungkin melempar ke luar, supaya pembaca tahu mana yang berisiko.
   Pengecualian: `try` di dalam loop boleh diperlebar kalau ada masalah
   performa.
3. **`await` berurutan padahal bisa paralel adalah bug performa.** Dua operasi
   yang tidak saling bergantung dijalankan dengan `Promise.all`.
4. **`Promise.all` gagal seluruhnya kalau satu gagal.** Kalau kegagalan
   sebagian masih berguna, pakai `Promise.allSettled`.
5. **Lempar error kustom** kalau `Error` bawaan tidak cukup membawa informasi.
   Lebih baik melempar daripada mengembalikan objek berisi properti error.

## Yang ditandai kedaluwarsa

Empat aturan dari panduan Airbnb yang tidak saya pakai, beserta alasannya.

| Aturan Airbnb | Kenapa tidak dipakai |
|---|---|
| "Jangan pakai iterator; utamakan fungsi higher-order di atas `for-of`" | `for...of` jelas dan sering lebih mudah dibaca, dan untuk data besar lebih cepat. Rantai `map/filter` bukan selalu lebih bersih |
| "Jangan pakai generator untuk sekarang" | Ditulis saat generator masih baru. Sekarang wajar, meski jarang dibutuhkan |
| "Hindari `++` dan `--`" | Murni selera; serahkan ke linter kalau tim memang mau |
| "Method boleh `return this` untuk chaining" | Lihat skill `clean-code`: chaining itu pilihan desain pustaka, bukan default |

## Referensi

- `references/tipe-koersi.md` — tabel koersi, `==` vs `===`, `??` vs `||`
- `references/async.md` — pola async, error, paralel vs berurutan
- `references/modul.md` — ekspor, impor, batas modul
- `references/desain-tipe.md` — bentuk tipe, union diskriminan, strict, generic

## Lihat juga

Dirujuk lewat nama, bukan path:

- `mattpocock-skills:domain-modeling` — menamai konsep domain sebelum memilih
  bentuk tipenya
- `mattpocock-skills:tdd` — alur merah-hijau-refactor
- 10 skill pola desain JavaScript patterns.dev: `singleton-pattern`,
  `observer-pattern`, `module-pattern`, `factory-pattern`, `proxy-pattern`,
  `mediator-pattern`, `command-pattern`, `mixin-pattern`,
  `prototype-pattern`, `flyweight-pattern`
