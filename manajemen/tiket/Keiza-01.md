---
kode: Keiza-01
judul: Siapkan laptop dan unduh dataset UCI HAR
pic: 3
minggu: 1
mulai: 2027-01-04
target: 2027-01-10
jam: 8
butuh: tidak ada
platform: MATLAB, GitHub Desktop, browser
---

## Tujuan

Laptop siap dipakai dan dataset sudah terbuka di komputer. Dataset ini berisi rekaman gerak 30 orang yang sudah diberi label, dan dipakai untuk mengajari model.

## Langkah

- [ ] Ikuti [persiapan anggota](docs/02-mulai-dari-nol.md) sampai selesai: akun GitHub, GitHub Desktop, akun MathWorks, MATLAB
- [ ] Di MATLAB, ketik `ver` lalu Enter. Pastikan muncul Statistics and Machine Learning Toolbox
- [ ] Selesaikan kursus gratis MATLAB Onramp di matlabacademy.mathworks.com (sekitar 2 jam)
- [ ] Unduh dataset dari [halaman UCI HAR](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones)
- [ ] Ekstrak dua kali, karena ada zip di dalam zip
- [ ] Pindahkan folder `UCI HAR Dataset` ke dalam folder repo di laptop
- [ ] Buka GitHub Desktop. Folder dataset tidak boleh muncul di daftar perubahan, karena sudah diabaikan lewat `.gitignore`
- [ ] Buka `README.txt` dan `activity_labels.txt` di folder dataset, cocokkan urutan label 1 sampai 6 dengan tabel di [panduan teknis](docs/06-panduan-teknis.md)

## Cara tahu sudah benar

- [ ] Di folder `UCI HAR Dataset/train/Inertial Signals` ada 9 berkas
- [ ] GitHub Desktop tidak menampilkan berkas dataset sama sekali

## Yang dikumpulkan

Screenshot hasil `ver` dan isi folder dataset, sebagai komentar tiket.
