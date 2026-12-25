---
kode: Sandy-08
judul: Rakit main.mlx yang jalan sekali klik
pic: 1
minggu: 8
mulai: 2027-02-22
target: 2027-02-28
jam: 8
butuh: Sandy-07, Keiza-08
platform: MATLAB Live Editor
---

## Tujuan

Reviewer membuka satu berkas, menekan Run, dan langsung melihat hasil tanpa mengubah kode.

## Langkah

- [ ] Tunggu `data/sample/uci_sample.mat` dari [[Keiza-08]], targetnya Rabu 24 Februari
- [ ] Di MATLAB pilih New, Live Script, simpan sebagai `main.mlx` di folder utama
- [ ] Isi dengan:

```matlab
%% 1. Persiapan
addpath("src")
load("models/cnn1d_6kanal.mat", "net", "classNames")
load("models/rotasi.mat", "R")
prediktor = @(X) scores2label(minibatchpredict(net, X), classNames);

%% 2. Demo pada sampel dataset
S = load("data/sample/uci_sample.mat");
[ringkasan, akurasi] = evaluateModel(S.TSample, prediktor(S.XSample), "Sampel UCI HAR")

%% 3. Demo pada rekaman HP
X = preprocessPhoneLog("data/rekaman/P1_WALKING_s2.mat", R);
plotTimeline(prediktor(X), "Rekaman HP: berjalan")
```

- [ ] Tambahkan teks penjelasan berbahasa Inggris di antara bagian, karena reviewernya internasional
- [ ] Tutup MATLAB, buka lagi, tekan Run dari keadaan kosong
- [ ] Minta satu anggota menjalankannya di laptopnya
- [ ] Hanya ketua yang mengubah `main.mlx`, karena berkas ini tidak bisa digabung otomatis oleh Git

## Cara tahu sudah benar

- [ ] Berjalan tanpa error dari keadaan kosong, tanpa dataset lengkap
- [ ] Selesai kurang dari 2 menit

## Yang dikumpulkan

`main.mlx` lewat Pull Request.
