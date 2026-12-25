---
kode: Keiza-02
judul: Tulis fungsi pembaca dataset
pic: 3
minggu: 2
mulai: 2027-01-11
target: 2027-01-17
jam: 8
butuh: Keiza-01
platform: MATLAB
---

## Tujuan

Satu fungsi yang memuat seluruh dataset. Semua anggota memakai fungsi ini, jadi tidak ada yang membaca berkas dengan cara berbeda.

## Langkah

- [ ] Buat branch baru bernama `Keiza-02-baca-dataset` di GitHub Desktop
- [ ] Di MATLAB, klik New Script, ketik kode ini, simpan sebagai `src/loadUciHar.m`:

```matlab
function data = loadUciHar(rootDir, split)
% Memuat UCI HAR. split = "train" atau "test".
    baca = @(f) readmatrix(f, FileType="text", Delimiter=" ", ...
        ConsecutiveDelimitersRule="join", LeadingDelimitersRule="ignore");
    folder = fullfile(rootDir, split);
    data.features = baca(fullfile(folder, "X_" + split + ".txt"));
    y             = baca(fullfile(folder, "y_" + split + ".txt"));
    data.subjects = baca(fullfile(folder, "subject_" + split + ".txt"));

    nama = ["WALKING","WALKING_UPSTAIRS","WALKING_DOWNSTAIRS", ...
            "SITTING","STANDING","LAYING"];
    data.labels = categorical(y, 1:6, nama);

    kanal = ["body_acc_x","body_acc_y","body_acc_z", ...
             "body_gyro_x","body_gyro_y","body_gyro_z", ...
             "total_acc_x","total_acc_y","total_acc_z"];
    data.signals = zeros(numel(y), 128, numel(kanal));
    for k = 1:numel(kanal)
        berkas = fullfile(folder, "Inertial Signals", kanal(k) + "_" + split + ".txt");
        data.signals(:,:,k) = baca(berkas);
    end
end
```

- [ ] Uji di Command Window, dari folder utama repo:

```matlab
addpath("src")
train = loadUciHar("UCI HAR Dataset", "train");
test  = loadUciHar("UCI HAR Dataset", "test");
size(train.features)   % harus 7352 561
size(train.signals)    % harus 7352 128 9
size(test.signals)     % harus 2947 128 9
any(isnan(train.signals), "all")   % harus 0
```

- [ ] Tambahkan komentar dengan kata katamu sendiri pada baris yang menurutmu sulit
- [ ] Jelaskan kode ini ke satu anggota lain lewat telepon atau tatap muka, sekitar 5 menit

## Cara tahu sudah benar

- [ ] Ketiga ukuran di atas sama persis
- [ ] Tidak ada NaN

## Yang dikumpulkan

`src/loadUciHar.m` lewat Pull Request, dengan screenshot hasil uji.
