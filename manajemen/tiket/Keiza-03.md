---
kode: Keiza-03
judul: Lihat dan pahami datanya
pic: 3
minggu: 3
mulai: 2027-01-18
target: 2027-01-24
jam: 8
butuh: Keiza-02
platform: MATLAB
---

## Tujuan

Gambar yang menunjukkan bentuk sinyal tiap aktivitas, dan jawaban sumbu mana yang membawa gravitasi. Jawaban ini menentukan cara memasang HP di tiket [[Bimo-02]].

## Langkah

- [ ] Buat `src/eksplorasi.m`:

```matlab
addpath("src")
train = loadUciHar("UCI HAR Dataset", "train");

figure; histogram(train.labels); title("Jumlah potongan per aktivitas")
exportgraphics(gcf, "laporan/gambar/jumlah-data.png", Resolution=200)

aktivitas = categories(train.labels);
figure; tiledlayout(3,2)
for i = 1:numel(aktivitas)
    idx = find(train.labels == aktivitas{i}, 1);
    nexttile
    plot((0:127)/50, squeeze(train.signals(idx,:,7:9)))
    title(aktivitas{i}, Interpreter="none"); xlabel("detik"); ylabel("g")
end
legend("x","y","z")
exportgraphics(gcf, "laporan/gambar/contoh-sinyal.png", Resolution=200)

rata = zeros(6,3);
for i = 1:6
    pilih = train.labels == aktivitas{i};
    rata(i,:) = squeeze(mean(train.signals(pilih,:,7:9), [1 2]))';
end
array2table(rata, VariableNames=["x","y","z"], RowNames=aktivitas)
```

- [ ] Jalankan, lalu simpan tabel rata rata yang muncul
- [ ] Jawab di komentar tiket: saat STANDING, sumbu mana yang mendekati 1 g? Saat LAYING, sumbu mana?
- [ ] Beri tahu penanggung jawab [[Bimo-02]] hasilnya di hari yang sama
- [ ] Tulis 3 sampai 5 kalimat pengamatan: aktivitas mana yang sinyalnya paling mirip, dan kenapa

## Cara tahu sudah benar

- [ ] Dua gambar tersimpan di `laporan/gambar`
- [ ] Sinyal berjalan terlihat bergelombang, sinyal duduk terlihat hampir datar

## Yang dikumpulkan

`src/eksplorasi.m`, dua gambar, dan jawaban di komentar.
