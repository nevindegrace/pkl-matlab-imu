---
kode: Bimo-11X
judul: Opsional: sensor Arduino dan MPU6050
pic: 2
minggu: 8
mulai: 2027-02-15
target: 2027-03-21
jam: 12
butuh: Bimo-06
platform: Arduino Uno, modul MPU6050, 4 kabel jumper, MATLAB Support Package for Arduino Hardware
opsional: ya
---

## Tujuan

Menunjukkan bahwa model yang sama bisa menerima data dari sensor di luar HP. Kerjakan hanya kalau semua tiket wajib milikmu sudah selesai tepat waktu. Tiket ini tidak memengaruhi persentase progres.

## Langkah

- [ ] Pastikan syarat di [panduan hardware](docs/07-hardware.md) terpenuhi, dan ketua setuju
- [ ] Rangkai saat USB tercabut: VCC ke 5V, GND ke GND, SDA ke A4, SCL ke A5
- [ ] Di MATLAB buka Add-Ons, Get Hardware Support Packages, pasang Arduino
- [ ] Hubungkan dan coba baca satu kali:

```matlab
serialportlist                                   % lihat nama port
a   = arduino("PORT_KAMU", "Uno", Libraries="I2C");
imu = mpu6050(a, SampleRate=50, SamplesPerRead=50);
readAcceleration(imu)                            % m/s^2, salah satu sumbu sekitar 9,8
readAngularVelocity(imu)                         % rad/s, sekitar 0 saat diam
```

- [ ] Rekam 60 detik dan simpan dengan format yang sama seperti rekaman HP, mengikuti kode di panduan hardware
- [ ] Jalankan `preprocessPhoneLog` dan model tanpa mengubah keduanya
- [ ] Tulis perbedaan hasil antara HP dan MPU6050

## Cara tahu sudah benar

- [ ] Rekaman Arduino lolos `preprocessPhoneLog`
- [ ] Model memberi tebakan untuk rekaman itu

## Yang dikumpulkan

Kode, satu rekaman contoh, foto rangkaian, dan ringkasan setengah halaman.
