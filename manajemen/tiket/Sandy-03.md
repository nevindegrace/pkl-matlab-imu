---
kode: Sandy-03
judul: Siapkan data untuk deep learning
pic: 1
minggu: 3
mulai: 2027-01-18
target: 2027-01-24
jam: 8
butuh: Keiza-02, Sandy-02
platform: MATLAB, Deep Learning Toolbox
---

## Tujuan

Mengubah data menjadi bentuk yang diterima jaringan, dan menyisihkan orang tertentu sebagai data validasi.

Analogi: validasi itu seperti soal tryout. Kalau soal tryout sudah pernah dibahas saat latihan, nilainya tidak bisa dipercaya. Karena itu pemisahannya per orang, bukan acak per potongan.

## Langkah

- [ ] Buat `src/toSequenceCells.m`:

```matlab
function X = toSequenceCells(signals)
% N x 128 x C menjadi cell N x 1, tiap sel 128 x C (waktu x kanal)
    X = squeeze(num2cell(permute(signals, [2 3 1]), [1 2]));
end
```

- [ ] Buat `src/siapkanDataDL.m`:

```matlab
function d = siapkanDataDL(rootDir, kanal)
% kanal 4:9 = gyro xyz dan total_acc xyz, yaitu yang tersedia di HP
    train = loadUciHar(rootDir, "train");
    test  = loadUciHar(rootDir, "test");
    X = toSequenceCells(train.signals(:,:,kanal));

    orang = unique(train.subjects);
    isVal = ismember(train.subjects, orang(end-3:end));   % 4 orang untuk validasi
    d.XTrain = X(~isVal);   d.TTrain = train.labels(~isVal);
    d.XVal   = X(isVal);    d.TVal   = train.labels(isVal);
    d.XTest  = toSequenceCells(test.signals(:,:,kanal));
    d.TTest  = test.labels;
end
```

- [ ] Uji:

```matlab
addpath("src")
d = siapkanDataDL("UCI HAR Dataset", 4:9);
size(d.XTrain{1})                       % harus 128 6
numel(d.XTrain) + numel(d.XVal)         % harus 7352
summary(d.TVal)                         % keenam aktivitas harus ada
```

## Cara tahu sudah benar

- [ ] Ukuran satu sel 128 x 6
- [ ] Jumlah data latih ditambah validasi sama dengan 7352

## Yang dikumpulkan

Dua fungsi di atas lewat Pull Request.
