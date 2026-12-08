# Fungsi

## Satu pekerjaan

Aturan tunggal yang paling berpengaruh. Fungsi yang mengerjakan lebih dari satu
hal sulit disusun ulang, sulit diuji, dan sulit dinalar.

```js
function prosesPelanggan(daftar) {
  daftar.forEach((p) => {
    const rekam = db.cari(p);
    if (rekam.aktif) {
      kirimEmail(p);
    }
  });
}

function pelangganAktif(daftar) {
  return daftar.filter((p) => db.cari(p).aktif);
}

function kirimEmailKe(daftar) {
  daftar.forEach(kirimEmail);
}
```

Uji cepat: kalau nama yang jujur untuk fungsi itu butuh kata "dan", pecah.

## Jumlah argumen

Satu atau dua ideal. Tiga sebaiknya dihindari. Lebih dari tiga menciptakan
ledakan kombinasi kasus uji.

```js
function buatMenu(judul, isi, tombol, bisaDibatalkan) {}

function buatMenu({ judul, isi, tombol, bisaDibatalkan }) {}
```

Objek bernama juga membuat pemanggilnya terbaca sendiri. Tapi kalau tidak ada
nama yang pas untuk objek pembungkusnya, itu tanda fungsinya mengerjakan terlalu
banyak hal — bukan tanda butuh pembungkus.

## Boolean flag

Flag memberi tahu pemanggil bahwa fungsi ini punya lebih dari satu jalur.

```js
function buatFile(nama, sementara) {
  if (sementara) {
    fs.create(`./temp/${nama}`);
  } else {
    fs.create(nama);
  }
}

function buatFile(nama) {
  fs.create(nama);
}

function buatFileSementara(nama) {
  buatFile(`./temp/${nama}`);
}
```

Opsi di dalam objek bernama tetap boleh, karena terbaca di sisi pemanggil:
`hapus(id, { paksa: true })`.

## Satu tingkat abstraksi

Fungsi yang mencampur orkestrasi tingkat tinggi dengan detail tingkat rendah
memaksa pembaca berpindah tingkat terus-menerus. Pecah per tingkat, dan efeknya
bonus: bagian-bagiannya jadi bisa diuji sendiri.

## Efek samping

Fungsi punya efek samping kalau melakukan apa pun selain menerima nilai dan
mengembalikan nilai: menulis file, memanggil jaringan, mengubah state global,
mencatat log.

Efek samping tidak bisa dihindari; yang bisa adalah **memusatkannya**. Simpan di
sedikit tempat yang jelas, jangan tersebar di seluruh logika.

```js
let namaSekarang = "Budi Santoso";

function pisahNama() {
  namaSekarang = namaSekarang.split(" ");
}

function pisahNama(nama) {
  return nama.split(" ");
}
```

## Jangan ubah milik pemanggil

Objek dan array di JavaScript bersifat mutable, dan fungsi bisa mengubahnya
tanpa pemanggil tahu. Kembalikan salinan baru.

```js
function tambahItem(keranjang, item) {
  keranjang.push(item);
}

function tambahItem(keranjang, item) {
  return [...keranjang, item];
}
```

Pengecualian sah: struktur data besar yang disalin akan merugikan performa secara
terukur. Kalau begitu, namanya harus mengumumkan mutasinya
(`urutkanDiTempat`), dan pengukurannya harus ada.

## Jangan menulis ke global

Menambah method ke prototype bawaan bisa bentrok dengan pustaka lain, dan
pemakainya baru tahu saat error muncul di produksi. Pakai kelas atau fungsi
sendiri.

## Error

Error yang dilempar itu bagus — artinya kegagalan terdeteksi. Yang buruk adalah
menelannya.

```js
try {
  lakukan();
} catch (e) {
  console.log(e);
}

try {
  lakukan();
} catch (e) {
  log.error(e);
  tampilkanKeUser(e);
  throw e;
}
```

Sama berlaku untuk promise yang rejeksinya tidak ditangani. Kalau sebuah blok
dibungkus `try`, berarti kamu sudah menduga ada kegagalan di situ — jadi harus
ada rencana untuk saat itu terjadi.

## Kondisional

Enkapsulasi kondisi rumit jadi fungsi bernama:

```js
if (ikan.panjang > 10 && ikan.hidup && !ikan.ditandai) {
}

function layakDipanen(ikan) {
  return ikan.panjang > 10 && ikan.hidup && !ikan.ditandai;
}

if (layakDipanen(ikan)) {
}
```

Hindari kondisi negatif — `if (!tidakAktif)` memaksa pembaca memutar logika dua
kali.

Tapi jangan menghapus `if` dengan menambah hierarki kelas. Lihat bagian "sering
salah dikutip" di SKILL.md.

## Default parameter

Lebih bersih daripada short-circuit, dengan satu jebakan yang harus diingat:
default hanya mengisi `undefined`.

```js
function sapa(nama = "Tamu") {
  return `Halo ${nama}`;
}

sapa("");
sapa(null);
sapa(undefined);
```

`sapa("")` menghasilkan "Halo ", bukan "Halo Tamu". Nilai falsy lain — `0`,
`false`, `null`, `NaN` — juga lolos. Kalau yang diinginkan menolak semua falsy,
tulis pemeriksaannya eksplisit.

## Tata letak

Fungsi pemanggil ditaruh dekat fungsi yang dipanggil, idealnya pemanggil di
atas. Kode dibaca dari atas ke bawah seperti koran.
