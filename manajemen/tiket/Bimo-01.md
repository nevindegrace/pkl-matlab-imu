---
kode: Bimo-01
judul: Siapkan laptop dan coba rekam dengan MATLAB Mobile
pic: 2
minggu: 1
mulai: 2027-01-04
target: 2027-01-10
jam: 8
butuh: tidak ada
platform: MATLAB, MATLAB Mobile di HP, MATLAB Drive, GitHub Desktop
---

## Tujuan

HP bisa merekam gerakan dan hasilnya bisa dibuka di laptop. HP adalah hardware utama proyek ini, karena sensor IMU sudah ada di dalamnya.

## Langkah

- [ ] Ikuti [persiapan anggota](docs/02-mulai-dari-nol.md) sampai selesai
- [ ] Selesaikan kursus gratis MATLAB Onramp di matlabacademy.mathworks.com (sekitar 2 jam)
- [ ] Pasang aplikasi MATLAB Mobile dari Play Store atau App Store, login dengan akun MathWorks
- [ ] Buka menu Sensors. Nyalakan hanya Acceleration dan Angular Velocity
- [ ] Pastikan Position dalam keadaan mati, supaya lokasi kamu tidak ikut terekam
- [ ] Atur Sample Rate menjadi 50 Hz, pilih simpan sebagai log, nyalakan Auto Upload
- [ ] Taruh HP di meja, tekan Start, tunggu 30 detik, tekan Stop
- [ ] Buka drive.mathworks.com, masuk ke folder MobileSensorData, unduh berkas `sensorlog_...mat`
- [ ] Buka berkas itu di MATLAB:

```matlab
S = load("sensorlog_20270105_100000.mat");   % ganti dengan nama berkas kamu
whos -file sensorlog_20270105_100000.mat
head(S.Acceleration)
```

- [ ] Tulis nama variabel dan nama kolom yang muncul di komentar tiket, karena dipakai di tiket [[Bimo-03]]

## Cara tahu sudah benar

- [ ] Ada variabel `Acceleration` dan `AngularVelocity`
- [ ] Saat HP telentang di meja, nilai Z percepatan sekitar 9,8

## Yang dikumpulkan

Screenshot hasil `whos` dan `head` sebagai komentar tiket.
