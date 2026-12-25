---
kode: Keiza-08
judul: Sampel data, tes otomatis, dan logbook Februari
pic: 3
minggu: 8
mulai: 2027-02-22
target: 2027-02-28
jam: 8
butuh: Keiza-07, Sandy-06
platform: MATLAB, GitHub Actions
---

## Tujuan

Sampel kecil untuk demo, satu tes cepat LULUS atau GAGAL, dan logbook Februari selesai.

## Langkah

- [ ] Buat sampel paling lambat Rabu 24 Februari, karena ditunggu [[Sandy-08]]:

```matlab
addpath("src"); rng(1)
d = siapkanDataDL("UCI HAR Dataset", 4:9);
idx = randperm(numel(d.TTest), 300);
XSample = d.XTest(idx);  TSample = d.TTest(idx);
save("data/sample/uci_sample.mat", "XSample", "TSample")
```

- [ ] Buat `tests/verifyPipeline.m`. Ganti 0.85 dengan akurasi model kalian dikurangi 0.03:

```matlab
addpath("src")
S = load("data/sample/uci_sample.mat");
load("models/cnn1d_6kanal.mat", "net", "classNames")
tebak = scores2label(minibatchpredict(net, S.XSample), classNames);
akurasi = mean(tebak == S.TSample);
assert(akurasi >= 0.85, "GAGAL: akurasi %.2f di bawah ambang", akurasi)
disp("LULUS")
```

- [ ] Ingatkan semua anggota melengkapi catatan harian paling lambat 27 Februari
- [ ] Pimpin rapat evaluasi, isi `logbook/evaluasi/2027-02.md`
- [ ] Jalankan workflow "3. Susun logbook bulanan" untuk 2027-02, baca dan perbaiki, lalu serahkan ke ketua untuk dikirim ke dosen

## Cara tahu sudah benar

- [ ] Tes menampilkan LULUS di dua laptop berbeda
- [ ] PDF logbook Februari lengkap

## Yang dikumpulkan

Sampel, tes, dan logbook Februari.
