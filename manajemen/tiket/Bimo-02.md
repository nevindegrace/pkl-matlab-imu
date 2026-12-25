---
kode: Bimo-02
judul: Buat protokol rekaman dan tentukan posisi HP
pic: 2
minggu: 2
mulai: 2027-01-11
target: 2027-01-17
jam: 8
butuh: Bimo-01
platform: MATLAB Mobile, strap pinggang, MATLAB
---

## Tujuan

Aturan rekaman yang sama untuk ketiga anggota. Kalau posisi HP berubah ubah, model akan salah menebak walaupun modelnya bagus.

## Langkah

- [ ] Siapkan strap atau tas pinggang yang menahan HP dengan kuat
- [ ] Pasang HP di pinggang dengan posisi miring (landscape), layar menghadap keluar
- [ ] Berdiri diam 20 detik sambil merekam, lalu lihat rata rata tiap sumbu:

```matlab
S = load("sensorlog_berdiri.mat");
mean(S.Acceleration{:,:}) / 9.80665     % tiga angka: x, y, z dalam satuan g
```

- [ ] Putar HP sampai pola angkanya mirip dataset. Dataset UCI HAR punya gravitasi di sumbu x saat berdiri, jadi angka pertama harus mendekati +1 dan dua angka lain mendekati 0. Cocokkan lagi dengan temuan tiket [[Keiza-03]]
- [ ] Foto posisi HP yang benar tanpa memperlihatkan wajah, simpan sebagai `docs/gambar/posisi-hp.jpg`
- [ ] Baca [target data dan saran gerakan](docs/08-pengambilan-data.md), pakai sebagai dasar protokol
- [ ] Tulis `docs/protokol-rekaman.md` berisi: foto posisi, pengaturan aplikasi, urutan rekam, aturan nama berkas, dan aturan keselamatan
- [ ] Pakai urutan rekam ini: tekan Start, pasang HP, diam 5 detik, lakukan aktivitas 60 detik, diam 5 detik, tekan Stop
- [ ] Pakai nama berkas ini: `P1_WALKING_s1.mat` artinya peserta P1, berjalan, sesi 1
- [ ] Tulis aturan keselamatan: tangga dilalui pelan, satu tangan memegang pegangan, tidak merekam sendirian di tangga

## Cara tahu sudah benar

- [ ] Saat berdiri, angka x berada di antara 0,9 dan 1,1
- [ ] Anggota lain bisa mengikuti protokol tanpa bertanya

## Yang dikumpulkan

`docs/protokol-rekaman.md` dan foto lewat Pull Request.
