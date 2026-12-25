---
kode: Keiza-07
judul: Uji model klasik pada data HP dan buat tabel banding
pic: 3
minggu: 7
mulai: 2027-02-15
target: 2027-02-21
jam: 8
butuh: Keiza-06, Bimo-06
platform: MATLAB
---

## Tujuan

Tabel yang membandingkan ML klasik dan deep learning, di dataset dan di data HP.

## Langkah

- [ ] Jalankan model klasik pada rekaman HP:

```matlab
addpath("src")
load("models/ensemble_fitur.mat", "mdlFitur")
keTensor  = @(X) permute(cat(3, X{:}), [3 1 2]);          % cell menjadi N x 128 x 6
prediktor = @(X) predict(mdlFitur, extractFeatures(keTensor(X)));
T = ujiRekaman(prediktor);
groupsummary(T, "aktivitas", "mean", "akurasi")
writetable(T, "laporan/hp-ensemble-awal.csv")
```

- [ ] Setelah matriks R dari [[Bimo-07]] siap, ulangi dengan `ujiRekaman(prediktor, R)`, simpan `laporan/hp-ensemble-akhir.csv`
- [ ] Ukur kecepatan kedua model dengan `timeit` untuk 1 window
- [ ] Susun `laporan/perbandingan.csv` dengan kolom: model, akurasi dataset, akurasi HP sesi 2, ukuran berkas, waktu per window
- [ ] Buat satu diagram batang dari tabel itu, simpan di `laporan/gambar/perbandingan.png`

## Cara tahu sudah benar

- [ ] Kedua model diuji pada rekaman yang sama persis
- [ ] Setiap angka di tabel bisa dilacak ke berkas CSV

## Yang dikumpulkan

Tabel, diagram, dan kesimpulan 3 kalimat.
