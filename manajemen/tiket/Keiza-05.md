---
kode: Keiza-05
judul: Buat fitur sendiri dari sinyal mentah
pic: 3
minggu: 5
mulai: 2027-02-01
target: 2027-02-07
jam: 8
butuh: Keiza-04
platform: MATLAB, Statistics and Machine Learning Toolbox
---

## Tujuan

Model klasik yang bisa dipakai di data HP. Rekaman HP tidak punya 561 fitur siap pakai, jadi fiturnya harus kita hitung sendiri.

## Langkah

- [ ] Buat `src/extractFeatures.m`:

```matlab
function F = extractFeatures(signals)
% N x 128 x C menjadi N x 4C: rata rata, simpangan baku, RMS, rentang
    N = size(signals, 1);
    ringkas = @(A) reshape(A, N, []);
    F = [ringkas(mean(signals, 2)), ringkas(std(signals, 0, 2)), ...
         ringkas(sqrt(mean(signals.^2, 2))), ...
         ringkas(max(signals, [], 2) - min(signals, [], 2))];
end
```

- [ ] Latih dan simpan:

```matlab
addpath("src"); rng(1)
train = loadUciHar("UCI HAR Dataset", "train");
test  = loadUciHar("UCI HAR Dataset", "test");
kanal = 4:9;
Ftr = extractFeatures(train.signals(:,:,kanal));
Fte = extractFeatures(test.signals(:,:,kanal));
size(Ftr)                                   % harus 7352 24
mdlFitur = compact(fitcensemble(Ftr, train.labels, Method="Bag", NumLearningCycles=100));
akurasi = mean(predict(mdlFitur, Fte) == test.labels)
save("models/ensemble_fitur.mat", "mdlFitur", "kanal")
```

- [ ] Bandingkan akurasinya dengan hasil 561 fitur di tiket [[Keiza-04]]
- [ ] Coba tambah satu fitur pilihanmu, misalnya median atau energi. Catat apakah akurasi naik

## Cara tahu sudah benar

- [ ] Ukuran fitur 7352 x 24
- [ ] Ukuran berkas model di bawah 50 MB

## Yang dikumpulkan

`src/extractFeatures.m`, model, dan perbandingan akurasi di komentar.
