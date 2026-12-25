---
kode: Sandy-05
judul: Latih 1D CNN penuh
pic: 1
minggu: 5
mulai: 2027-02-01
target: 2027-02-07
jam: 8
butuh: Sandy-04
platform: MATLAB, Deep Learning Toolbox
---

## Tujuan

Model 1D CNN pertama yang layak dipakai, dilatih dari 6 kanal yang sama dengan sensor HP.

## Langkah

- [ ] Selesaikan Deep Learning Onramp
- [ ] Kalau tidak ada lisensi kampus, aktifkan trial MATLAB 30 hari sekarang dan catat tanggal habisnya di komentar
- [ ] Buat `src/trainCnn.m`:

```matlab
function [net, classNames, info] = trainCnn(d, maxEpochs)
% d berasal dari siapkanDataDL
    rng(1)
    classNames = categories(d.TTrain);
    C = size(d.XTrain{1}, 2);
    layers = [
        sequenceInputLayer(C, Normalization="zscore")
        convolution1dLayer(5, 32, Padding="causal")
        reluLayer
        layerNormalizationLayer
        convolution1dLayer(5, 64, Padding="causal")
        reluLayer
        layerNormalizationLayer
        globalAveragePooling1dLayer
        fullyConnectedLayer(numel(classNames))
        softmaxLayer];
    options = trainingOptions("adam", MaxEpochs=maxEpochs, MiniBatchSize=64, ...
        InitialLearnRate=0.001, Shuffle="every-epoch", ...
        ValidationData={d.XVal, d.TVal}, Metrics="accuracy", ...
        Plots="training-progress", Verbose=false);
    [net, info] = trainnet(d.XTrain, d.TTrain, layers, "crossentropy", options);
end
```

- [ ] Latih dan simpan:

```matlab
addpath("src")
kanalDipakai = 4:9;
d = siapkanDataDL("UCI HAR Dataset", kanalDipakai);
[net, classNames] = trainCnn(d, 30);
YTest = scores2label(minibatchpredict(net, d.XTest), classNames);
akurasiTes = mean(YTest == d.TTest)
save("models/cnn1d_6kanal.mat", "net", "classNames", "kanalDipakai")
```

- [ ] Simpan grafik training ke `laporan/gambar/training-cnn.png`
- [ ] Tulis hasil di tabel percobaan `docs/percobaan-model.md`: tanggal, model, kanal, epoch, akurasi validasi, akurasi tes

## Cara tahu sudah benar

- [ ] Berkas `models/cnn1d_6kanal.mat` bisa dimuat ulang dan memberi akurasi yang sama
- [ ] Akurasi validasi dan akurasi latih tidak terpaut jauh. Kalau jauh, model terlalu menghafal

## Yang dikumpulkan

`src/trainCnn.m`, model, dan tabel percobaan.
