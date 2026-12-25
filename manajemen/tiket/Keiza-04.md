---
kode: Keiza-04
judul: Baseline ML klasik dengan 561 fitur
pic: 3
minggu: 4
mulai: 2027-01-25
target: 2027-01-31
jam: 8
butuh: Keiza-02
platform: MATLAB, Statistics and Machine Learning Toolbox
---

## Tujuan

Angka patokan dari model sederhana. Tanpa patokan, kita tidak tahu apakah deep learning memang lebih baik.

## Langkah

- [ ] Selesaikan Machine Learning Onramp (sekitar 2 jam)
- [ ] Buat `src/baseline561.m`:

```matlab
addpath("src"); rng(1)
train = loadUciHar("UCI HAR Dataset", "train");
test  = loadUciHar("UCI HAR Dataset", "test");
Xtr = train.features;  ytr = train.labels;

model = {fitcknn(Xtr, ytr, NumNeighbors=5, Standardize=true), ...
         fitcecoc(Xtr, ytr, Learners=templateSVM(KernelFunction="linear", Standardize=true)), ...
         fitcensemble(Xtr, ytr, Method="Bag", NumLearningCycles=100)};
nama = ["KNN"; "SVM linear"; "Bagged trees"];
akurasi = zeros(3,1);
for i = 1:3
    tebak = predict(model{i}, test.features);
    akurasi(i) = mean(tebak == test.labels);
    figure; confusionchart(test.labels, tebak, RowSummary="row-normalized");
    title(nama(i))
    exportgraphics(gcf, "laporan/gambar/cm-561-" + i + ".png", Resolution=200)
end
hasil = table(nama, akurasi)
writetable(hasil, "laporan/hasil-561.csv")
```

- [ ] Baca confusion matrix: baris adalah aktivitas sebenarnya, kolom adalah tebakan model
- [ ] Tulis di komentar: dua aktivitas yang paling sering tertukar dan dugaan penyebabnya

## Cara tahu sudah benar

- [ ] Ketiga akurasi muncul dan jauh di atas 17%
- [ ] Menjalankan ulang skrip menghasilkan angka yang sama

## Yang dikumpulkan

`src/baseline561.m`, `laporan/hasil-561.csv`, dan tiga gambar confusion matrix.
