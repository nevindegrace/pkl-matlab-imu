---
kode: Bimo-07
judul: Betulkan arah sumbu HP
pic: 2
minggu: 7
mulai: 2027-02-15
target: 2027-02-21
jam: 8
butuh: Bimo-06
platform: MATLAB
---

## Tujuan

Mencari dan membetulkan perbedaan arah antara HP kita dan HP di dataset. Selesaikan paling lambat Kamis 18 Februari karena ditunggu [[Sandy-07]] dan [[Keiza-07]].

Analogi: dataset ditulis dengan peta yang utaranya di atas, sedangkan HP kita bisa saja memegang peta miring. Matriks R memutar petanya.

## Langkah

- [ ] Bandingkan rata rata tiap sumbu, hanya memakai sesi 1:

```matlab
addpath("src")
train = loadUciHar("UCI HAR Dataset", "train");
meta  = readtable("data/metadata_rekaman.csv", TextType="string");
for a = ["STANDING","SITTING","LAYING"]
    ds = squeeze(mean(train.signals(train.labels == a, :, 7:9), [1 2]))';
    berkas = meta.file(meta.aktivitas == a & meta.sesi == 1);
    hp = zeros(numel(berkas), 3);
    for i = 1:numel(berkas)
        X = preprocessPhoneLog(fullfile("data/rekaman", berkas(i)));
        M = vertcat(X{:});
        hp(i,:) = mean(M(:,4:6));
    end
    fprintf("%-9s dataset %6.2f %6.2f %6.2f | HP %6.2f %6.2f %6.2f\n", a, ds, mean(hp,1))
end
```

- [ ] Kalau sumbunya sudah cocok, R adalah `eye(3)` dan langkah ini selesai
- [ ] Kalau tertukar, susun R. Contoh HP dipasang tegak sehingga gravitasi ada di y, sedangkan dataset di x:

```matlab
R = [0 1 0; -1 0 0; 0 0 1];    % x baru = y lama, y baru = minus x lama
det(R)                          % harus 1, artinya putaran murni
```

- [ ] Jalankan ulang perbandingan dengan `preprocessPhoneLog(berkas, R)`
- [ ] Simpan R ke `models/rotasi.mat` dan tulis cara menemukannya di `docs/protokol-rekaman.md`
- [ ] Buat gambar berdampingan: satu window WALKING dari dataset dan satu dari HP

## Cara tahu sudah benar

- [ ] `det(R)` bernilai 1
- [ ] Pada STANDING, sumbu dengan nilai terbesar sudah sama antara HP dan dataset

## Yang dikumpulkan

`models/rotasi.mat`, gambar pembanding, dan penjelasan.
