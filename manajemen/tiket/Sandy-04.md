---
kode: Sandy-04
judul: Training percobaan pertama dan logbook Januari
pic: 1
minggu: 4
mulai: 2027-01-25
target: 2027-01-31
jam: 8
butuh: Sandy-03
platform: MATLAB, Deep Learning Toolbox, GitHub Actions
---

## Tujuan

Memastikan jaringan bisa dilatih dari awal sampai akhir memakai training singkat, dan logbook Januari selesai disusun.

## Langkah

- [ ] Buat `src/percobaanCnn.m` dan jalankan:

```matlab
addpath("src"); rng(1)
d = siapkanDataDL("UCI HAR Dataset", 4:9);
layers = [
    sequenceInputLayer(6, Normalization="zscore")
    convolution1dLayer(5, 32, Padding="causal")
    reluLayer
    globalAveragePooling1dLayer
    fullyConnectedLayer(6)
    softmaxLayer];
options = trainingOptions("adam", MaxEpochs=3, MiniBatchSize=64, ...
    ValidationData={d.XVal, d.TVal}, Metrics="accuracy", ...
    Plots="training-progress", Verbose=false);
tic
net = trainnet(d.XTrain, d.TTrain, layers, "crossentropy", options);
toc
```

- [ ] Catat lama training dan akurasi validasi di komentar tiket
- [ ] Hitung perkiraan waktu untuk 30 epoch: lama training dibagi 3 lalu dikali 30
- [ ] Ingatkan anggota melengkapi catatan harian paling lambat 30 Januari
- [ ] Pimpin rapat evaluasi bulan, isi `logbook/evaluasi/2027-01.md` bersama
- [ ] Jalankan workflow "3. Susun logbook bulanan", pilih 2027-01, ikuti [panduan logbook](docs/04-logbook.md)
- [ ] Baca hasil PDF, perbaiki catatan yang kurang jelas, jalankan ulang bila perlu
- [ ] Kirim logbook Januari ke dosen

## Cara tahu sudah benar

- [ ] Akurasi validasi jauh di atas 17%, yaitu nilai tebakan acak untuk 6 kelas
- [ ] PDF logbook Januari memuat catatan ketiga anggota

## Yang dikumpulkan

`src/percobaanCnn.m`, screenshot grafik training, dan PDF logbook Januari di folder `logbook`.
