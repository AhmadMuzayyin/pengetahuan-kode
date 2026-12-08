# Penamaan

## Ukuran nama yang benar

Cukup panjang untuk menjelaskan sepenuhnya apa itu atau apa yang dilakukannya,
tanpa jadi sulit dibaca. Dua arah salahnya sama buruk.

```js
const d = 86400000;
const millisecondsInOneSingleCalendarDayOfTwentyFourHours = 86400000;

const SEHARI_MS = 86400000;
```

## Bisa dicari

Angka dan string mentah tidak bisa di-grep dengan makna. Beri nama konstanta.

```js
setTimeout(kirimUlang, 86400000);

const SEHARI_MS = 86400000;
setTimeout(kirimUlang, SEHARI_MS);
```

## Satu kosakata untuk satu konsep

Pilih satu kata dan pakai di seluruh basis kode.

```js
getUserInfo();
fetchClientData();
ambilPelangganRecord();

getPelanggan();
```

Berlaku juga untuk pasangan: `buat`/`hapus`, bukan `buat`/`destroy`.

## Variabel penjelas

Pecah ekspresi yang padat jadi nama, bukan komentar.

```js
if (pelanggan.tagihan > 0 && pelanggan.jatuhTempo < hariIni && !pelanggan.bypass) {
}

const telatBayar = pelanggan.tagihan > 0 && pelanggan.jatuhTempo < hariIni;
const bolehDiisolir = telatBayar && !pelanggan.bypass;
if (bolehDiisolir) {
}
```

## Jangan paksa pembaca mengingat pemetaan

Nama satu huruf memaksa pembaca menelusuri ke atas untuk tahu artinya.

```js
daftar.forEach((p) => {
  kirim(p);
});

daftar.forEach((pelanggan) => {
  kirim(pelanggan);
});
```

Pengecualian yang diterima luas: `i` untuk indeks loop pendek, `e` untuk event
di handler satu baris.

## Jangan ulangi konteks

Kalau nama kelas atau objeknya sudah mengatakannya, jangan diulang di
propertinya.

```js
const pelanggan = {
  pelangganNama: "Budi",
  pelangganAlamat: "Sumenep",
};

const pelanggan = {
  nama: "Budi",
  alamat: "Sumenep",
};
```

## Nama fungsi mengatakan yang dilakukan

Nama harus memberi tahu pemanggil apa yang terjadi, termasuk efeknya.

```js
kirim(pesan);

kirimPesanWa(pesan);
```

Fungsi yang mengembalikan boolean dinamai sebagai pernyataan: `sudahBayar`,
`bisaDiisolir`, `adaRouterOnline`.

## Konsistensi kapitalisasi

Aturannya subjektif; yang tidak subjektif adalah konsistensinya. Pilih satu
konvensi per jenis (kelas, fungsi, konstanta) dan pakai di mana-mana. Serahkan
penegakannya ke linter, jangan ke diskusi.
