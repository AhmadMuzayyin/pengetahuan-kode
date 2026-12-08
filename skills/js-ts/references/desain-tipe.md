# Desain tipe

## Biarkan inferensi bekerja

Anotasi wajib hanya di API yang diekspor. Untuk sisanya, inferensi compiler
sudah cukup dan anotasi berlebih justru jadi beban perawatan.

```ts
const nama: string = "Budi";
const jumlah: number = 10;

const nama = "Budi";
const jumlah = 10;
```

Anotasi tetap berguna untuk ekspresi rumit yang tipenya tidak jelas dibaca.
Untuk tipe kembalian fungsi non-ekspor, keputusannya di penulis; peninjau boleh
meminta anotasi kalau tipenya sulit dipahami.

## `interface` untuk objek, alias untuk sisanya

```ts
type Pelanggan = {
  id: string;
  nama: string;
};

interface Pelanggan {
  id: string;
  nama: string;
}
```

Keduanya hampir setara, jadi pilih satu demi konsistensi. Pilihannya
`interface` karena punya keunggulan teknis pada tampilan error dan performa
compiler.

Alias tetap dipakai untuk yang tidak bisa dimodelkan interface: union, tuple,
tipe terkondisi, dan primitif bernama.

```ts
type Status = "aktif" | "isolir" | "nonaktif";
type Koordinat = [number, number];
```

## Tipe struktural: tulis tipenya di deklarasi

TypeScript bertipe struktural — nilai cocok dengan tipe kalau punya setidaknya
semua properti yang dibutuhkan.

```ts
const konfigBuruk = {
  host: "localhost",
  port: 3306,
};

const konfig: KonfigDb = {
  host: "localhost",
  port: 3306,
};
```

Pada versi pertama, tipenya diambil dari objeknya sendiri. Kalau ada properti
yang salah nama atau kurang, error-nya muncul di tempat objek itu **dipakai**,
bukan di tempat dibuat. Pada versi kedua, error muncul tepat di deklarasinya.

Pakai interface untuk mendefinisikan tipe struktural, bukan kelas.

## Union diskriminan

Cara memodelkan state yang mustahil jadi mustahil ditulis.

```ts
interface HasilBuruk {
  sukses: boolean;
  data?: Pelanggan;
  error?: string;
}

type Hasil =
  | { sukses: true; data: Pelanggan }
  | { sukses: false; error: string };
```

Pada versi pertama, `{ sukses: true, error: "gagal" }` lolos compiler, dan tiap
pembaca `data` harus memeriksa `undefined`. Pada versi kedua, memeriksa
`sukses` langsung mempersempit tipenya:

```ts
if (hasil.sukses) {
  pakai(hasil.data);
} else {
  log(hasil.error);
}
```

## Hindari `any`, pakai `unknown`

`any` adalah supertipe sekaligus subtipe dari semua tipe dan mengizinkan akses
properti apa pun. Ia menutupi kesalahan serius dan membatalkan guna tipe
statis.

Tiga jalan keluar, berurutan:
1. Beri tipe yang lebih spesifik.
2. Pakai `unknown`, lalu persempit dengan type guard.
3. Bungkam peringatan linter dan tulis alasannya.

```ts
function proses(data: any) {
  return data.nama;
}

function proses(data: unknown) {
  if (typeof data === "object" && data !== null && "nama" in data) {
    return String(data.nama);
  }
  throw new Error("bentuk data tidak dikenali");
}
```

`unknown` tidak mengizinkan akses properti sembarangan — itulah gunanya.

## Assertion itu tidak aman

`x as T` dan `y!` hanya membungkam compiler. Keduanya tidak menambah
pemeriksaan runtime apa pun, jadi program bisa crash di tempat yang tidak
terduga.

```ts
const el = document.getElementById("form") as HTMLFormElement;

const el = document.getElementById("form");
if (!(el instanceof HTMLFormElement)) {
  throw new Error("elemen form tidak ditemukan");
}
```

Kalau yakin assertion-nya aman karena sifat lokal kode, tulis alasannya di
pesan commit atau jawaban chat — bukan sebagai komentar di file, mengikuti
aturan `CLAUDE.md`.

## `{}`, `object`, dan wrapper

| Tulis | Artinya |
|---|---|
| `string`, `number`, `boolean` | primitif; selalu huruf kecil |
| `String`, `Number`, `Boolean` | tipe wrapper; **jangan dipakai** |
| `{}` | apa pun kecuali `null` dan `undefined` |
| `object` | apa pun kecuali primitif, `null`, dan `undefined` |
| `unknown` | apa pun, tanpa izin akses properti |

Jangan pernah memanggil tipe wrapper sebagai konstruktor.

## `null` atau `undefined`

Tidak ada panduan umum yang menyatakan satu lebih baik. Banyak API JavaScript
memakai `undefined` (`Map.get`), banyak API DOM memakai `null`
(`Element.getAttribute`). Pilih sesuai konteks, lalu konsisten di dalam satu
modul.

Yang penting: jangan pakai keduanya untuk arti yang berbeda dalam satu tipe
tanpa menjelaskan bedanya.

## Opsi tsconfig

`strict: true` wajib. Opsi berikut **sudah termasuk** di dalamnya:

`noImplicitAny`, `strictNullChecks`, `strictFunctionTypes`,
`strictBindCallApply`, `strictPropertyInitialization`, `noImplicitThis`,
`useUnknownInCatchVariables`, `alwaysStrict`.

Yang **tidak** termasuk `strict` dan layak dinyalakan terpisah:

| Opsi | Menangkap |
|---|---|
| `noUncheckedIndexedAccess` | `arr[0]` dianggap mungkin `undefined` — sumber crash yang sering |
| `exactOptionalPropertyTypes` | beda antara properti tidak ada dan properti bernilai `undefined` |
| `noImplicitOverride` | method yang menimpa induk tanpa kata `override` |
| `noFallthroughCasesInSwitch` | `case` tanpa `break` yang tidak disengaja |
| `noUnusedLocals`, `noUnusedParameters` | sisa kode mati |

`noUncheckedIndexedAccess` yang paling banyak menemukan bug nyata, dan juga
yang paling banyak menimbulkan error saat dinyalakan di basis kode lama. Kalau
dinyalakan di proyek berjalan, siapkan waktu untuk membereskannya.

## Generic

Generic berguna kalau tipe keluaran **bergantung** pada tipe masukan. Kalau
tidak, itu hanya lapisan.

```ts
function ambil<T>(url: string): Promise<T> {
  return fetch(url).then((r) => r.json());
}
```

Contoh di atas adalah generic yang hanya muncul di posisi kembalian — pemanggil
yang menentukan `T`, dan tidak ada yang memverifikasi bahwa responsnya memang
berbentuk `T`. Efeknya sama dengan `as T`: tidak aman, hanya terlihat aman.
Lebih baik kembalikan `unknown` dan validasi di pemanggil.
