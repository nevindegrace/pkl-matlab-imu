---
kode: Sandy-06
judul: Bandingkan CNN dengan BiLSTM dan pilih model final
pic: 1
minggu: 6
mulai: 2027-02-08
target: 2027-02-14
jam: 8
butuh: Sandy-05, Keiza-06
platform: MATLAB, Deep Learning Toolbox
---

## Tujuan

Satu model final yang dipilih berdasarkan angka, bukan perasaan.

## Langkah

- [ ] Latih BiLSTM dengan data yang sama. Salin `trainCnn.m` menjadi `src/trainBilstm.m` dan ganti bagian layers:

```matlab
layers = [
    sequenceInputLayer(C, Normalization="zscore")
    bilstmLayer(100, OutputMode="last")
    dropoutLayer(0.3)
    fullyConnectedLayer(numel(classNames))
    softmaxLayer];
```

- [ ] Coba dua perubahan pada CNN, satu per satu: jumlah filter 64 dan 128, lalu learning rate 0.0005
- [ ] Catat semua percobaan di `docs/percobaan-model.md`, termasuk yang hasilnya jelek
- [ ] Pilih model dari akurasi validasi, bukan akurasi tes. Data tes hanya dibuka sekali di akhir supaya hasilnya jujur
- [ ] Nilai model terpilih dengan `evaluateModel` dari tiket [[Keiza-06]]
- [ ] Simpan model final di `models/cnn1d_6kanal.mat`, tulis alasan pemilihan dalam 3 kalimat

## Cara tahu sudah benar

- [ ] Tabel percobaan memuat minimal 4 baris
- [ ] Model final bisa dimuat di laptop anggota lain

## Yang dikumpulkan

`src/trainBilstm.m`, model final, tabel percobaan.
