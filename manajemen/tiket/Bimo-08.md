---
kode: Bimo-08
judul: Grafik garis waktu dan video demo
pic: 2
minggu: 8
mulai: 2027-02-22
target: 2027-02-28
jam: 8
butuh: Bimo-07, Sandy-06
platform: MATLAB, perekam layar, HP
---

## Tujuan

Bukti yang mudah dipahami orang awam: grafik tebakan sepanjang waktu dan video pendek.

## Langkah

- [ ] Buat `src/plotTimeline.m` paling lambat Rabu 24 Februari, karena dipakai [[Sandy-08]]:

```matlab
function plotTimeline(tebakan, judul)
% Satu tebakan per 1,28 detik (window 128 sampel, langkah 64, 50 Hz)
    t = (0:numel(tebakan)-1) * 64/50;
    kelas = categories(tebakan);
    figure
    stairs(t, double(tebakan), LineWidth=2)
    yticks(1:numel(kelas)); yticklabels(kelas); ylim([0.5 numel(kelas)+0.5])
    set(gca, TickLabelInterpreter="none")
    xlabel("detik"); title(judul, Interpreter="none"); grid on
end
```

- [ ] Rekam 3 sesi campuran, satu per orang, mengikuti urutan di [target data dan saran gerakan](docs/08-pengambilan-data.md). Simpan di `data/sample`, misalnya `P1_CAMPURAN_s1.mat`, dan jangan dimasukkan ke metadata
- [ ] Catat detik perpindahan gerakannya di komentar tiket
- [ ] Tampilkan hasilnya dengan `plotTimeline`, simpan gambarnya ke `laporan/gambar/garis-waktu.png`
- [ ] Rekam video demo 1 sampai 2 menit: HP di pinggang, gerakan, lalu grafik hasilnya. Wajah orang lain jangan ikut terekam
- [ ] Unggah video ke YouTube sebagai Unlisted atau ke Google Drive dengan akses tautan, tulis linknya di komentar

## Cara tahu sudah benar

- [ ] Grafik menunjukkan perubahan berdiri, berjalan, berdiri
- [ ] Video bisa dibuka dari mode penyamaran browser

## Yang dikumpulkan

`src/plotTimeline.m`, gambar, dan link video.
