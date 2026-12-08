# Async dan error

Sumber: bagian error dari Google TypeScript Style Guide. Sisanya praktik mapan,
bukan dari ketiga sumber utama plugin ini — buku Sync & Async di YDKJS edisi 2
belum ditulis.

## Berurutan padahal bisa paralel

Kesalahan performa paling sering di kode async.

```ts
const pelanggan = await ambilPelanggan(id);
const tagihan = await ambilTagihan(id);
const router = await ambilRouter(id);

const [pelanggan, tagihan, router] = await Promise.all([
  ambilPelanggan(id),
  ambilTagihan(id),
  ambilRouter(id),
]);
```

Versi pertama memakan waktu jumlah ketiganya; versi kedua memakan waktu yang
terlama saja.

Berurutan tetap benar kalau operasi berikutnya **butuh** hasil sebelumnya.
Periksa dulu: apakah argumen panggilan kedua berasal dari hasil panggilan
pertama? Kalau tidak, paralelkan.

## `all` versus `allSettled`

`Promise.all` menolak begitu ada satu yang gagal, dan hasil yang sudah selesai
terbuang.

```ts
const hasil = await Promise.allSettled(daftarRouter.map(cekRouter));
const online = hasil.filter((h) => h.status === "fulfilled");
```

Pakai `allSettled` kalau kegagalan sebagian masih berguna — misalnya memeriksa
banyak router di mana satu router mati tidak boleh membatalkan pemeriksaan
sisanya.

## Jangan telan rejeksi

```ts
simpan(data);

await simpan(data);

void simpan(data).catch(log.error);
```

Baris pertama menjalankan promise lalu melupakannya: kalau gagal, tidak ada
yang tahu. Kalau memang sengaja tidak ditunggu, nyatakan dengan `void` dan
pasang `catch`.

## Blok `try` yang fokus

Batasi isi `try` ke baris yang benar-benar bisa melempar.

```ts
try {
  const data = await ambil(id);
  const hasil = hitung(data);
  render(hasil);
} catch (e) {
  tampilkanError(e);
}

let data;
try {
  data = await ambil(id);
} catch (e) {
  tampilkanError(e);
  return;
}
const hasil = hitung(data);
render(hasil);
```

Versi kedua memberi tahu pembaca bahwa hanya `ambil` yang berisiko. Di versi
pertama, error dari `render` ikut tertangkap dan disalahartikan sebagai
kegagalan pengambilan data.

Pengecualian: `try` di dalam loop bisa jadi masalah performa; melebarkan `try`
hingga mencakup seluruh loop boleh.

## Error

Selalu `new Error()`, dan hanya lempar `Error`.

```ts
throw "pelanggan tidak ditemukan";

throw new Error("pelanggan tidak ditemukan");
```

JavaScript mengizinkan melempar nilai apa pun, tapi stack trace hanya terisi
kalau yang dilempar adalah `Error`. Melempar string berarti kehilangan jejak
asal kegagalan.

Buat error kustom kalau `Error` bawaan tidak cukup membawa informasi:

```ts
class RouterTidakTerjangkau extends Error {
  constructor(readonly routerId: string) {
    super(`router ${routerId} tidak terjangkau`);
    this.name = "RouterTidakTerjangkau";
  }
}
```

Lebih baik melempar daripada mengembalikan objek berisi properti error atau
menerima parameter penampung error.

## `catch` di TypeScript

Dengan opsi `useUnknownInCatchVariables` (termasuk di dalam `strict`), variabel
`catch` bertipe `unknown`, bukan `any`. Jadi harus dipersempit dulu.

```ts
try {
  await lakukan();
} catch (e) {
  if (e instanceof RouterTidakTerjangkau) {
    jadwalkanUlang(e.routerId);
    return;
  }
  throw e;
}
```

Melempar ulang error yang tidak dikenali lebih baik daripada menelannya.

## Timeout

Operasi jaringan tanpa batas waktu bisa menggantung selamanya dan menahan
sumber daya.

```ts
const ac = new AbortController();
const t = setTimeout(() => ac.abort(), 5000);
try {
  return await fetch(url, { signal: ac.signal });
} finally {
  clearTimeout(t);
}
```

`finally` penting: tanpa itu timer tetap hidup walau permintaan sudah selesai.
