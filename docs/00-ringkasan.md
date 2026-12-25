# Rancangan PKL: Human Motion Recognition Using IMUs

## Ringkasan keputusan

Submission dikirim paling lambat **Jumat 5 Maret 2027**, sebelum libur panjang Nyepi dan Lebaran pada 6 sampai 15 Maret. Sisa bulan Maret dipakai untuk menjawab reviewer dan menulis laporan.

| Pertanyaan | Jawaban |
| --- | --- |
| Perlu repo baru? | Ya, dan sudah ada: `nevindegrace/pkl-matlab-imu`. Satu repo untuk kode, tiket, logbook, dan laporan |
| Privat atau publik? | Publik, sesuai syarat MathWorks. Artinya tiket, komentar, dan logbook bisa dibaca siapa pun, jadi jangan pernah menulis NIM, nomor HP, atau alamat |
| Pembagian kerja? | 33 tiket: 11 tiket atau sekitar 88 jam per orang, ketua ikut mengerjakan |
| Memantau progres? | Dasbor otomatis di tab Issues, biasanya diperbarui dalam 1 sampai 2 menit setelah langkah dicentang |
| Logbook? | Isi formulir singkat setiap selesai bekerja. Logbook bulanan disusun otomatis menjadi PDF dan Word |
| Target data? | 36 rekaman HP dari 3 orang dan 6 gerakan sampai 14 Februari, lalu 3 rekaman campuran untuk demo |
| Hardware dikerjakan 1 orang? | Satu orang bertanggung jawab, tiga orang ikut merekam data. Rinciannya di bab Hardware |

## Jadwal

| Minggu | Tanggal | Ketua (K) | Anggota 2 (D) | Anggota 3 (S) |
| --- | --- | --- | --- | --- |
| 1 | 4 sampai 10 Jan | Izin dan registrasi | Laptop dan dataset | Laptop dan MATLAB Mobile |
| 2 | 11 sampai 17 Jan | Latihan GitHub, contoh CNN | Fungsi pembaca data | Protokol rekaman |
| 3 | 18 sampai 24 Jan | Data untuk deep learning | Visualisasi data | Pengubah format rekaman |
| 4 | 25 sampai 31 Jan | Training percobaan, **logbook Januari** | Baseline ML klasik | Rekaman gelombang 1 |
| 5 | 1 sampai 7 Feb | Latih 1D CNN | Fitur buatan sendiri | Periksa mutu rekaman |
| 6 | 8 sampai 14 Feb | Pilih model final | Alat penilai model | Rekaman gelombang 2 |
| 7 | 15 sampai 21 Feb | Uji CNN di data HP | Uji ML klasik di data HP | Betulkan arah sumbu |
| 8 | 22 sampai 28 Feb | Rakit main.mlx | Tes, **logbook Februari** | Grafik dan video demo |
| 9 | 1 sampai 5 Mar | **Kirim ke MathWorks** | README | Uji salinan bersih |
| 10 | 6 sampai 15 Mar | Libur | Libur | Libur |
| 11 | 16 sampai 21 Mar | Bab 1 dan 3 | Bab 2 dan 4 | Bab 3 dan 5 |
| 12 | 22 sampai 28 Mar | **Laporan akhir** | Slide presentasi | **Logbook Maret** |
| Cadangan | 29 sampai 31 Mar | Revisi dosen | Revisi dosen | Revisi dosen |

Tanggal merah lain yang sudah diperhitungkan: 5 Januari (Isra Mikraj), 5 dan 6 Februari (Imlek), 25 dan 26 Maret (Wafat Yesus Kristus). [Sumber SKB libur 2027](https://setneg.go.id/baca/index/inilah_skb_3_menteri_libur_nasional_dan_cuti_bersama_2027)

## Platform yang dibutuhkan

| Platform | Untuk apa | Biaya | Siapa |
| --- | --- | --- | --- |
| GitHub | Kode, tiket, logbook, progres | Gratis | Semua |
| GitHub Desktop | Mengirim pekerjaan tanpa Terminal | Gratis | Semua |
| MATLAB atau MATLAB Online | Menulis dan menjalankan kode | Lisensi kampus, atau versi basic gratis dengan batas jam | Semua |
| Statistics and Machine Learning Toolbox | Model klasik dan grafik evaluasi | Ikut lisensi MATLAB | Semua |
| Deep Learning Toolbox | 1D CNN dan BiLSTM | Ikut lisensi MATLAB | Semua, karena main.mlx memakainya |
| MATLAB Mobile dan MATLAB Drive | Merekam sensor HP | Gratis | Semua, dikelola Anggota 3 |
| Strap pinggang | Menahan HP saat merekam | Perkiraan Rp75.000, satu untuk bertiga | Anggota 3 |
| Google Drive | Cadangan dan video | Gratis | Semua |

## Yang harus dipastikan sebelum 10 Januari

- Dosen setuju proyek ini dikerjakan bertiga, dan jumlah 88 jam per orang mencukupi. Kalau kurang, tambah tiket, jangan menambah jam fiktif.
- Lisensi MATLAB tersedia untuk ketiga laptop. Kalau hanya trial 30 hari, aktifkan pada 1 Februari supaya mencakup training sampai main.mlx.
- MathWorks tidak mencantumkan lama review. Sertifikat bisa saja terbit setelah Maret, jadi minta persetujuan dosen untuk memakai bukti submission sementara.
