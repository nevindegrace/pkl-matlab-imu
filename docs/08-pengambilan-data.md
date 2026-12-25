# Target pengambilan data dan saran gerakan

Target utama: **36 rekaman dari 3 orang selesai 14 Februari**, ditambah 3 rekaman campuran untuk demo sampai 28 Februari. Setelah itu data dikunci.

## Apa kata ketentuan MathWorks

[Halaman proyek 232](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/tree/main/projects/Human%20Motion%20Recognition%20Using%20IMUs) tidak menetapkan daftar gerakan wajib maupun jumlah data minimal. Yang tertulis di sana:

| Ketentuan di halaman proyek | Cara kita memenuhinya |
| --- | --- |
| Sinyal IMU boleh direkam sendiri atau diambil dari dataset terbuka | Model belajar dari UCI HAR, lalu diuji dengan rekaman sendiri |
| Classifier diuji dengan data dari MATLAB Mobile | 36 rekaman HP dari 3 anggota |
| Contoh gerakan yang disebut: tidur, berjalan, berlari, pose tubuh, gestur | Berbaring dan berjalan masuk target wajib. Berlari dan gestur masuk pilihan tambahan |
| Ikuti tindakan pencegahan saat memasang elektronik di tubuh | Aturan keselamatan di bawah |

Angka target di halaman ini adalah saran tim, bukan syarat dari MathWorks.

## Gerakan wajib

Enam gerakan ini dipilih karena sama persis dengan label di UCI HAR. Model hanya bisa menebak gerakan yang pernah dipelajarinya.

| Gerakan dan label | Cara melakukan | Lama | Hindari |
| --- | --- | --- | --- |
| Berjalan, `WALKING` | Jalan lurus di lantai datar dengan kecepatan biasa. Kalau ruangannya pendek, berbelok pelan | 60 detik | Berhenti di tengah, memegang HP |
| Naik tangga, `WALKING_UPSTAIRS` | Satu anak tangga per langkah, kecepatan tetap | Minimal 30 detik | Melompati anak tangga, turun di rekaman yang sama |
| Turun tangga, `WALKING_DOWNSTAIRS` | Satu anak tangga per langkah, tangan di pegangan | Minimal 30 detik | Terburu buru, melihat HP |
| Duduk, `SITTING` | Duduk tegak di kursi, kedua kaki di lantai | 60 detik | Bersandar jauh, menggoyangkan kaki |
| Berdiri, `STANDING` | Berdiri santai, berat badan di dua kaki | 60 detik | Berjalan kecil di tempat, bersandar |
| Berbaring, `LAYING` | Telentang di matras, diam | 60 detik | Miring atau tengkurap |

Setiap rekaman ditambah diam 5 detik di awal dan 5 detik di akhir. Bagian itu dibuang otomatis oleh kode.

## Target per bulan

| Bulan | Target | Batas | Tiket |
| --- | --- | --- | --- |
| Januari | Protokol siap, posisi HP benar, gelombang 1 selesai: 18 rekaman (3 orang x 6 gerakan) | 31 Januari | Bimo-02, Bimo-04 |
| Februari, minggu 5 | Semua rekaman gelombang 1 lolos pemeriksaan mutu, yang rusak direkam ulang | 7 Februari | Bimo-05 |
| Februari, minggu 6 | Gelombang 2 selesai di hari dan tempat berbeda, total 36 rekaman | 14 Februari | Bimo-06 |
| Februari, minggu 8 | 3 rekaman campuran untuk demo, satu per orang | 28 Februari | Bimo-08 |
| Maret | Tidak ada rekaman baru. Data dikunci supaya angka di README dan laporan tidak berubah | 1 Maret | Sandy-09 |

## Berapa banyak data yang didapat

Rekaman 60 detik menghasilkan sekitar 45 potongan, dan rekaman 30 detik sekitar 22 potongan.

| Cakupan | Rekaman | Gerak bersih | Potongan |
| --- | --- | --- | --- |
| 1 orang, 1 gelombang | 6 | 5 menit | 224 |
| 3 orang, 1 gelombang | 18 | 15 menit | 672 |
| **Total, 3 orang, 2 gelombang** | **36** | **30 menit** | **1.344** |

Jumlah ini dipakai untuk menguji dan memperbaiki arah sumbu, bukan untuk melatih model dari nol. Data latihnya tetap UCI HAR dengan 7.352 potongan. Karena potongan naik dan turun tangga lebih sedikit, laporkan akurasi per gerakan, jangan hanya rata rata keseluruhan.

## Syarat satu rekaman dianggap sah

- [ ] Nama berkas mengikuti pola `P1_WALKING_s1.mat`
- [ ] Tercatat di `data/metadata_rekaman.csv` dan berkasnya ada di `data/rekaman`
- [ ] Lolos `preprocessPhoneLog` tanpa error
- [ ] Besar gravitasi rata rata antara 0,9 dan 1,1 g
- [ ] Hanya berisi satu gerakan

Dasbor menghitung otomatis rekaman yang tercatat di metadata dan berkasnya ada. Mutu rekamannya tetap diperiksa di tiket Bimo-05.

## Rekaman campuran untuk demo

Satu rekaman per orang, disimpan di `data/sample` dengan nama `P1_CAMPURAN_s1.mat`. Rekaman ini tidak dimasukkan ke metadata.

| Orang | Urutan gerakan |
| --- | --- |
| P1 | Berdiri 20 detik, berjalan 30 detik, berdiri 20 detik |
| P2 | Duduk 20 detik, berdiri 20 detik, berjalan 30 detik |
| P3 | Berjalan 30 detik, naik tangga 20 detik, berdiri 20 detik |

Catat detik perpindahan gerakan memakai stopwatch HP lain. Tebakan di sekitar perpindahan boleh meleset, karena satu potongan bisa berisi dua gerakan.

## Gerakan tambahan, kalau target wajib sudah tercapai

| Gerakan | Nilai tambah | Yang harus diingat |
| --- | --- | --- |
| Berlari pelan | Disebut di halaman proyek MathWorks | Tidak ada di UCI HAR. Perlu data latih baru, misalnya dari HARTH, dan model harus dilatih ulang |
| Gestur tangan: angkat, ayun, putar pergelangan | Masuk bagian lanjutan: mengontrol MATLAB dengan gestur | HP dipegang, bukan di pinggang. Perlu model terpisah |

Jangan memasukkan gerakan tambahan ke metadata utama, karena model akan memaksanya menjadi salah satu dari enam label.

## Hari perekaman, sekitar 2 jam untuk 3 orang

1. Isi baterai HP, siapkan strap, dan pilih tempat: lorong datar, tangga dengan pegangan, kursi, dan matras.
2. Periksa aplikasi: 50 Hz, Acceleration dan Angular Velocity menyala, Position mati.
3. Bagi tugas: satu orang bergerak, satu orang memegang stopwatch, satu orang mencatat. Bergantian.
4. Rekam 10 detik berdiri, lalu cek sumbu x sekitar 9,8 m/s^2 sebelum mulai.
5. Urutan yang hemat tenaga: berbaring, duduk, berdiri, berjalan, naik tangga, turun tangga.
6. Setelah tiap orang selesai, langsung uji berkasnya. Rekam ulang di tempat kalau ada yang gagal.

## Keselamatan

- HP terikat kuat dan tidak menghalangi gerakan pinggang.
- Tangga dilalui pelan, satu tangan di pegangan, selalu ada teman yang mendampingi.
- Lantai kering, memakai sepatu.
- Berhenti kalau pusing, nyeri, atau lelah. Sesi bisa dipindah ke hari lain.
