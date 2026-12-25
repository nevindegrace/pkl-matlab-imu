# Hardware

Proyek ini tidak mewajibkan hardware khusus. HP sudah berisi sensor IMU, jadi HP adalah hardware utamanya.

## Dikerjakan satu orang atau bersama?

**Satu penanggung jawab, tiga pelaksana rekaman.** Anggota 3 memegang alat, protokol, dan kode pembacaan sensor. Ketiga anggota tetap ikut merekam.

| Pekerjaan | Siapa | Alasan |
| --- | --- | --- |
| Pengaturan sensor, protokol, dan kode pembaca | Anggota 3 saja | Satu cara pakai. Kalau tiga orang mengatur sendiri, datanya tidak seragam |
| Direkam saat bergerak | Ketiganya | Model perlu diuji pada orang yang berbeda |
| Memeriksa kode pembaca | Ketua sebagai peninjau | Kalau Anggota 3 berhalangan, ada orang kedua yang paham |

## Kesepakatan antarbagian

Hardware dan model dihubungkan oleh satu format. Selama format ini dipatuhi, sensornya boleh diganti tanpa mengubah model.

| Hal | Ketentuan |
| --- | --- |
| Isi berkas | `Acceleration` dan `AngularVelocity`, keduanya timetable dengan kolom X, Y, Z |
| Satuan mentah | m/s^2 dan rad/s |
| Setelah `preprocessPhoneLog` | Cell berisi matriks 128 x 6: gyro xyz lalu percepatan xyz dalam g, 50 Hz |
| Nama berkas | `P1_WALKING_s1.mat` |

## Urutan integrasi

1. Baca sensor saat diam. Salah satu sumbu harus sekitar 9,8 m/s^2 (S-01).
2. Tentukan posisi dan arah pemasangan (S-02).
3. Ubah ke format kesepakatan (S-03).
4. Uji dengan penebak palsu, untuk memastikan jalurnya benar sebelum model dipasang (S-05).
5. Betulkan arah sumbu (S-07).
6. Pasang model asli (K-07 dan D-07).
7. Rakit di main.mlx (K-08).

## Opsional: Arduino Uno dan MPU6050

Dikerjakan di tiket S-11X, hanya kalau tiga syarat ini terpenuhi: tiket wajib Anggota 3 tidak ada yang telat, komponennya sudah ada, dan ketua setuju. Kalau ragu, lewati. Proyek tetap memenuhi requirement tanpa bagian ini.

| Kaki MPU6050 | Arduino Uno |
| --- | --- |
| VCC | 5V, untuk modul GY-521 yang punya regulator. Cek tulisan di modulmu |
| GND | GND |
| SDA | A4 |
| SCL | A5 |

Keselamatan: rangkai saat USB tercabut, bungkus sambungan yang terbuka, pakai kabel USB cukup panjang, dan jangan merekam di tangga dengan alat berkabel.

Kode rekam dan simpan. Fungsi yang dipakai ada di [dokumentasi mpu6050](https://www.mathworks.com/help/matlab/supportpkg/arduinoio.mpu6050-system-object.html); susunannya belum diuji dengan alat, jadi periksa isi `data` sebelum lanjut:

```matlab
serialportlist                               % cari nama port, contoh /dev/cu.usbmodem1101 atau COM4
a   = arduino("PORT_KAMU", "Uno", Libraries="I2C");
imu = mpu6050(a, SampleRate=50, SamplesPerRead=50, OutputFormat="timetable");
semua = timetable();
for i = 1:60                                 % 60 kali baca, masing masing 50 sampel
    data = read(imu);
    semua = [semua; data];
end
head(semua)                                  % harus ada Acceleration dan AngularVelocity
release(imu)

waktu = semua.Properties.RowTimes;
nama  = ["X","Y","Z"];
Acceleration    = array2timetable(semua.Acceleration,    RowTimes=waktu, VariableNames=nama);
AngularVelocity = array2timetable(semua.AngularVelocity, RowTimes=waktu, VariableNames=nama);
save("data/sample/arduino_uji.mat", "Acceleration", "AngularVelocity")
```

Setelah itu jalankan `preprocessPhoneLog("data/sample/arduino_uji.mat")` seperti rekaman HP.
