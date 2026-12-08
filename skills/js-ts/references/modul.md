# Modul

## Hanya named export

```ts
export default class Pelanggan {}

export class Pelanggan {}
```

Dua alasan mekanis, bukan selera.

**Nama tidak kanonik.** Default export tidak membawa nama, jadi tiap file bisa
mengimpornya dengan nama berbeda. Mencari pemakaian sebuah simbol jadi sulit.

**Salah tulis lolos diam-diam.** Ini yang berbahaya:

```ts
export function hitungTagihan() {}

import { hitungTagihn } from "./tagihan";
```

Named import dengan nama salah menghasilkan error compile
(`TS2614: Module has no exported member`). Default import dengan nama salah
tetap lolos dan mengikat nilai yang salah, tanpa peringatan apa pun.

## Minimalkan permukaan ekspor

TypeScript tidak bisa membatasi visibilitas simbol yang sudah diekspor — tidak
ada "export tapi hanya untuk paket ini". Jadi ekspor berarti selamanya jadi API
publik modul itu.

Ekspor hanya yang dipakai dari luar modul. Tipe yang muncul di tanda tangan
fungsi yang diekspor terhitung dipakai dari luar, jadi harus diekspor juga
supaya pemakainya bisa menamainya.

## Jangan `export let`

Binding yang bisa berubah membuat alur mustahil dilacak, terutama lewat
re-export berlapis.

```ts
export let konfigurasi = bacaDefault();

let konfigurasi = bacaDefault();
export function getKonfigurasi() {
  return konfigurasi;
}
```

Untuk pola "ekspor salah satu dari dua nilai", lakukan pemeriksaannya dulu, lalu
ekspor sekali. Semua ekspor harus final setelah body modul selesai dieksekusi.

## Modul, bukan namespace

```ts
namespace Pelanggan {}

import { Pelanggan } from "./pelanggan";
```

`namespace` dilarang kecuali untuk berantarmuka dengan kode pihak ketiga.
Untuk memberi ruang nama secara semantik, pakai file terpisah. Jangan pakai
`import x = require('...')`.

## Impor

- **Jangan wildcard import** (`import * as x`) untuk modul kode sendiri.
  Pengecualian wajar: modul pihak ketiga yang memang dirancang begitu.
- **Satu path diimpor di satu tempat saja** dalam satu file. Dua baris `import`
  dari path yang sama membuat daftar impor sulit dibaca.
- **Semua `import` di atas** pernyataan lain.
- **Jangan sertakan ekstensi** untuk file JavaScript/TypeScript yang di-bundle.
- **Jangan re-export langsung dari impor** (`export { x } from './y'` di tengah
  file) kalau tujuannya hanya meneruskan; itu menyembunyikan asal simbol.

## Impor tipe

Pisahkan impor yang hanya dibutuhkan untuk tipe, supaya bundler bisa
membuangnya dan supaya pembaca tahu mana yang punya efek runtime.

```ts
import type { Pelanggan } from "./pelanggan";
import { simpanPelanggan } from "./pelanggan";
```

## Barrel file

File `index.ts` yang meneruskan ekspor banyak modul. Berguna untuk batas paket
yang jelas, merugikan di dalam satu paket.

Biayanya: mengimpor satu simbol dari barrel memuat seluruh modul yang
direferensikannya, jadi waktu start dan ukuran bundle naik, dan impor melingkar
jadi lebih mudah terjadi tanpa disadari.

Aturan praktis: boleh satu barrel di batas paket yang dipakai pihak luar;
jangan barrel untuk impor antar-file di dalam paket yang sama.

## Batas modul

Pertanyaan yang menentukan sebuah modul sudah benar isinya: kalau satu aturan
bisnis berubah, berapa file yang harus disentuh? Kalau jawabannya banyak dan
tersebar, batas modulnya salah — lihat `shotgun surgery` di skill `clean-code`.
