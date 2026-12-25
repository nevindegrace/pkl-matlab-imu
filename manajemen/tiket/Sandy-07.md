---
kode: Sandy-07
judul: Uji model deep learning pada data HP
pic: 1
minggu: 7
mulai: 2027-02-15
target: 2027-02-21
jam: 8
butuh: Sandy-06, Bimo-06
platform: MATLAB
---

## Tujuan

Mengetahui apakah model yang belajar dari dataset bisa mengenali gerakan kita sendiri. Ini bagian yang disebut langsung di deskripsi proyek MathWorks.

## Langkah

- [ ] Jalankan:

```matlab
addpath("src")
load("models/cnn1d_6kanal.mat", "net", "classNames")
prediktor = @(X) scores2label(minibatchpredict(net, X), classNames);
T = ujiRekaman(prediktor);
groupsummary(T, "aktivitas", "mean", "akurasi")
writetable(T, "laporan/hp-cnn-awal.csv")
```

- [ ] Tulis aktivitas yang paling baik dan paling buruk
- [ ] Bahas dengan penanggung jawab [[Bimo-07]] apakah penyebabnya arah sumbu
- [ ] Setelah matriks R dari [[Bimo-07]] siap, ulangi dengan `ujiRekaman(prediktor, R)` dan simpan `laporan/hp-cnn-akhir.csv`
- [ ] Laporkan angka sesi 2 sebagai hasil utama, sesuai aturan di protokol
- [ ] Kalau masih jelek, tulis apa adanya. Penurunan yang dijelaskan dengan baik tetap bernilai

## Cara tahu sudah benar

- [ ] Ada angka sebelum dan sesudah perbaikan arah sumbu
- [ ] Tidak ada rekaman yang dihapus hanya karena hasilnya jelek

## Yang dikumpulkan

Dua tabel hasil dan ringkasan 5 kalimat.
