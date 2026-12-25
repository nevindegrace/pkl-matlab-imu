---
kode: Bimo-05
judul: Periksa mutu rekaman dan buat penguji otomatis
pic: 2
minggu: 5
mulai: 2027-02-01
target: 2027-02-07
jam: 8
butuh: Bimo-04
platform: MATLAB
---

## Tujuan

Rekaman rusak ketahuan sebelum dipakai, dan ada satu fungsi untuk menguji model apa pun pada semua rekaman.

## Langkah

- [ ] Buat `src/cekRekaman.m`:

```matlab
addpath("src")
meta = readtable("data/metadata_rekaman.csv", TextType="string");
n = height(meta);
[jumlahWindow, gravitasi, sumbuX, getar] = deal(nan(n,1));
for i = 1:n
    X = preprocessPhoneLog(fullfile("data/rekaman", meta.file(i)));
    M = vertcat(X{:});
    jumlahWindow(i) = numel(X);
    gravitasi(i) = norm(mean(M(:,4:6)));   % harus sekitar 1
    sumbuX(i)    = mean(M(:,4));           % sekitar 1 saat tegak
    getar(i)     = mean(std(M(:,4:6)));    % kecil saat diam
end
cek = [meta(:,["file","aktivitas"]), table(jumlahWindow, gravitasi, sumbuX, getar)]
writetable(cek, "laporan/cek-rekaman.csv")
```

- [ ] Tandai rekaman yang janggal: gravitasi jauh dari 1, atau SITTING yang getarnya besar
- [ ] Rekam ulang yang janggal
- [ ] Buat `src/ujiRekaman.m`:

```matlab
function [T, tebakan] = ujiRekaman(prediktor, R)
% prediktor: fungsi yang menerima cell window dan mengembalikan label
    if nargin < 2, R = eye(3); end
    meta = readtable("data/metadata_rekaman.csv", TextType="string");
    akurasi = zeros(height(meta), 1);
    tebakan = cell(height(meta), 1);
    for i = 1:height(meta)
        X = preprocessPhoneLog(fullfile("data/rekaman", meta.file(i)), R);
        tebakan{i} = prediktor(X);
        akurasi(i) = mean(tebakan{i} == meta.aktivitas(i));
    end
    T = [meta, table(akurasi)];
end
```

- [ ] Uji sementara dengan penebak palsu yang selalu menjawab WALKING:

```matlab
palsu = @(X) repmat(categorical("WALKING"), numel(X), 1);
ujiRekaman(palsu)      % WALKING bernilai 1, aktivitas lain bernilai 0
```

## Cara tahu sudah benar

- [ ] Penebak palsu memberi 1 untuk WALKING dan 0 untuk lainnya
- [ ] Semua rekaman punya gravitasi antara 0,9 dan 1,1

## Yang dikumpulkan

Dua berkas kode dan `laporan/cek-rekaman.csv`.
