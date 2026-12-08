# Tipe dan koersi

## Dua fakta yang menjelaskan `==`

Mitos yang beredar: "`===` memeriksa tipe dan nilai, `==` hanya nilai." Itu
salah. Keduanya peka tipe. Bedanya: `==` mengizinkan koersi sampai tipenya
cocok, `===` tidak mengizinkan koersi sama sekali.

1. **Kalau tipe kedua operan sama, `==` berperilaku identik dengan `===`.**
   Spesifikasinya langsung mendelegasikan ke pembandingan ketat.
2. **Kalau tipenya beda, `==` mengoersi sampai cocok, dan cenderung ke angka.**

```js
"42" == 42
42 == 42
```

String `"42"` dikoersi menjadi angka `42`, bukan sebaliknya.

Meski begitu, aturan yang dipakai di sini tetap `===`. Alasannya ada di
SKILL.md bagian konflik #1.

## Satu pengecualian yang dipakai

```ts
if (x == null) {
}
```

Mencakup `null` dan `undefined` sekaligus. Ini satu-satunya `==` yang
diizinkan.

## `??` versus `||`

Beda perilakunya sumber bug yang sering, terutama untuk angka dan string.

```js
const batas = opsi.batas || 10;
const batas = opsi.batas ?? 10;
```

Kalau `opsi.batas` bernilai `0`, versi `||` menghasilkan `10` — salah. Versi
`??` menghasilkan `0` — benar.

`||` berganti pada semua falsy: `''`, `0`, `-0`, `0n`, `false`, `null`,
`undefined`, `NaN`.
`??` berganti hanya pada `null` dan `undefined`.

Aturan praktis: pakai `??` sebagai default, kecuali kamu memang ingin semua
falsy diganti.

## Default parameter

Default hanya mengisi `undefined`.

```js
function sapa(nama = "Tamu") {
  return `Halo ${nama}`;
}
```

| Pemanggilan | Hasil |
|---|---|
| `sapa()` | `Halo Tamu` |
| `sapa(undefined)` | `Halo Tamu` |
| `sapa("")` | `Halo ` |
| `sapa(null)` | `Halo null` |
| `sapa(0)` | `Halo 0` |

Kalau yang diinginkan menolak semua falsy, tulis eksplisit:

```js
function sapa(nama) {
  const n = nama || "Tamu";
  return `Halo ${n}`;
}
```

## Boolean shortcut

Boleh untuk nilai yang memang boolean. Untuk angka dan string, tulis
perbandingan eksplisit — supaya pembaca tidak perlu mengingat nilai apa saja
yang falsy.

```js
if (daftar.length) {
}
if (nama) {
}

if (daftar.length > 0) {
}
if (nama !== "") {
}
```

## Enum jangan dikoersi ke boolean

Nilai enum pertama default-nya `0`, jadi falsy; sisanya truthy.

```ts
enum Status {
  Aktif,
  Isolir,
  Nonaktif,
}

if (status) {
}

if (status !== Status.Aktif) {
}
```

Baris `if (status)` bernilai `false` untuk `Status.Aktif` — hampir pasti bukan
yang dimaksud.

## Koersi eksplisit

Pakai fungsi tanpa `new`, atau `!!`.

```ts
const s = String(x);
const b = Boolean(x);
const n = Number(x);
const b2 = !!x;

const s2 = new String(x);
```

`new String(x)` menghasilkan objek wrapper, bukan primitif — dan objek selalu
truthy, termasuk `new Boolean(false)`.

## Nilai falsy, daftar lengkap

`false`, `0`, `-0`, `0n`, `""`, `null`, `undefined`, `NaN`.

Semua yang lain truthy, termasuk `"0"`, `"false"`, `[]`, dan `{}`.
