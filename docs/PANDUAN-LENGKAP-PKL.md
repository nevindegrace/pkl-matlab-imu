# Rancangan PKL: Human Motion Recognition Using IMUs

MATLAB and Simulink Challenge Project nomor 232. Pelaksanaan 4 Januari sampai 31 Maret 2027 oleh tiga anggota. Disusun 25 Desember 2026.

Repo: https://github.com/nevindegrace/pkl-matlab-imu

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


## Daftar isi

- [Rancangan PKL: Human Motion Recognition Using IMUs](#rancangan-pkl-human-motion-recognition-using-imus)
- [Membuat dan mengisi repo](#membuat-dan-mengisi-repo)
- [Persiapan ketua](#persiapan-ketua)
- [Mulai dari nol](#mulai-dari-nol)
- [Cara kerja di GitHub](#cara-kerja-di-github)
- [Hardware](#hardware)
- [Target pengambilan data dan saran gerakan](#target-pengambilan-data-dan-saran-gerakan)
- [Logbook](#logbook)
- [Laporan akhir](#laporan-akhir)
- [Tiket Januari 2027](#tiket-januari-2027)
  - [K-01 Izin dosen, registrasi proyek, dan siapkan tim](#k-01-izin-dosen-registrasi-proyek-dan-siapkan-tim)
  - [K-02 Latihan Pull Request dan jalankan contoh resmi 1D CNN](#k-02-latihan-pull-request-dan-jalankan-contoh-resmi-1d-cnn)
  - [K-03 Siapkan data untuk deep learning](#k-03-siapkan-data-untuk-deep-learning)
  - [K-04 Training percobaan pertama dan logbook Januari](#k-04-training-percobaan-pertama-dan-logbook-januari)
  - [D-01 Siapkan laptop dan unduh dataset UCI HAR](#d-01-siapkan-laptop-dan-unduh-dataset-uci-har)
  - [D-02 Tulis fungsi pembaca dataset](#d-02-tulis-fungsi-pembaca-dataset)
  - [D-03 Lihat dan pahami datanya](#d-03-lihat-dan-pahami-datanya)
  - [D-04 Baseline ML klasik dengan 561 fitur](#d-04-baseline-ml-klasik-dengan-561-fitur)
  - [S-01 Siapkan laptop dan coba rekam dengan MATLAB Mobile](#s-01-siapkan-laptop-dan-coba-rekam-dengan-matlab-mobile)
  - [S-02 Buat protokol rekaman dan tentukan posisi HP](#s-02-buat-protokol-rekaman-dan-tentukan-posisi-hp)
  - [S-03 Ubah rekaman HP menjadi format dataset](#s-03-ubah-rekaman-hp-menjadi-format-dataset)
  - [S-04 Rekam data gelombang 1 dari tiga orang](#s-04-rekam-data-gelombang-1-dari-tiga-orang)
- [Tiket Februari 2027](#tiket-februari-2027)
  - [K-05 Latih 1D CNN penuh](#k-05-latih-1d-cnn-penuh)
  - [K-06 Bandingkan CNN dengan BiLSTM dan pilih model final](#k-06-bandingkan-cnn-dengan-bilstm-dan-pilih-model-final)
  - [K-07 Uji model deep learning pada data HP](#k-07-uji-model-deep-learning-pada-data-hp)
  - [K-08 Rakit main.mlx yang jalan sekali klik](#k-08-rakit-mainmlx-yang-jalan-sekali-klik)
  - [D-05 Buat fitur sendiri dari sinyal mentah](#d-05-buat-fitur-sendiri-dari-sinyal-mentah)
  - [D-06 Buat alat penilai model](#d-06-buat-alat-penilai-model)
  - [D-07 Uji model klasik pada data HP dan buat tabel banding](#d-07-uji-model-klasik-pada-data-hp-dan-buat-tabel-banding)
  - [D-08 Sampel data, tes otomatis, dan logbook Februari](#d-08-sampel-data-tes-otomatis-dan-logbook-februari)
  - [S-05 Periksa mutu rekaman dan buat penguji otomatis](#s-05-periksa-mutu-rekaman-dan-buat-penguji-otomatis)
  - [S-06 Rekam data gelombang 2](#s-06-rekam-data-gelombang-2)
  - [S-07 Betulkan arah sumbu HP](#s-07-betulkan-arah-sumbu-hp)
  - [S-08 Grafik garis waktu dan video demo](#s-08-grafik-garis-waktu-dan-video-demo)
- [Tiket Maret 2027](#tiket-maret-2027)
  - [K-09 Pemeriksaan akhir dan kirim ke MathWorks](#k-09-pemeriksaan-akhir-dan-kirim-ke-mathworks)
  - [K-10 Pantau review dan tulis Bab 1 serta Bab 3](#k-10-pantau-review-dan-tulis-bab-1-serta-bab-3)
  - [K-11 Gabungkan laporan akhir dan serahkan](#k-11-gabungkan-laporan-akhir-dan-serahkan)
  - [D-09 Tulis README untuk reviewer](#d-09-tulis-readme-untuk-reviewer)
  - [D-10 Tulis Bab 2 dan Bab 4](#d-10-tulis-bab-2-dan-bab-4)
  - [D-11 Slide presentasi dan latihan](#d-11-slide-presentasi-dan-latihan)
  - [S-09 Uji salinan bersih dan periksa privasi](#s-09-uji-salinan-bersih-dan-periksa-privasi)
  - [S-10 Tulis bagian data dan hardware serta Bab 5](#s-10-tulis-bagian-data-dan-hardware-serta-bab-5)
  - [S-11 Logbook Maret dan lampiran](#s-11-logbook-maret-dan-lampiran)
- [Tiket opsional](#tiket-opsional)
  - [S-11X Opsional: sensor Arduino dan MPU6050](#s-11x-opsional-sensor-arduino-dan-mpu6050)
- [Daftar sumber belajar](#daftar-sumber-belajar)

# Membuat dan mengisi repo

Repo sudah berisi semua yang dibutuhkan. Bagian ini menjelaskan isinya, supaya ketua bisa merawatnya sendiri.

| Folder | Isi |
| --- | --- |
| `docs` | Panduan tim, termasuk panduan teknis dengan penjelasan kode |
| `src`, `tests`, `models`, `data` | Kode, tes, model, dan data. Kosong di awal, diisi lewat tiket |
| `manajemen/tiket` | Sumber isi 34 tiket |
| `manajemen/tim.json` | Nama, username, dan peran anggota |
| `logbook` | Logbook bulanan dan lembar evaluasi |
| `laporan` | Kerangka lima bab dan lampiran |
| `.github` | Formulir logbook dan empat otomasi |

| Otomasi di tab Actions | Kapan berjalan | Hasil |
| --- | --- | --- |
| 1. Siapkan tiket | Ditekan ketua di awal | Label, tenggat bulanan, 34 tiket, dasbor |
| 2. Perbarui progres | Sendiri, setiap tiket atau catatan logbook berubah | Persentase per orang, per bulan, dan tiket yang telat |
| 3. Susun logbook bulanan | Ditekan di akhir bulan | Logbook MD, PDF, dan DOCX |
| 4. Gabung laporan akhir | Ditekan di akhir Maret | Laporan MD, PDF, dan DOCX |

Persentase dihitung dari langkah yang dicentang. Tiket terbuka paling tinggi 90%, dan menjadi 100% setelah hasilnya disetujui dan tiket ditutup.

# Persiapan ketua

Dikerjakan satu kali, sekitar 30 menit.

## Bagian A: undang anggota

1. Buka repo, klik **Settings**, lalu **Collaborators**.
2. Klik **Add people**, masukkan username GitHub anggota, klik **Add to repository**.
3. Ulangi untuk anggota kedua.
4. Minta mereka menerima undangan lewat email atau di github.com/notifications.

## Bagian B: buat semua tiket dengan satu tombol

1. Buka tab **Actions**. Kalau ada tombol untuk mengaktifkan workflow, klik.
2. Di kiri, klik **1. Siapkan tiket**.
3. Klik **Run workflow**, isi nama dan username kedua anggota, klik tombol hijau **Run workflow**.
4. Tunggu sekitar 2 menit sampai muncul centang hijau.
5. Buka tab **Issues**. Ada 34 tiket (33 wajib dan 1 opsional) dan satu dasbor progres.

Kalau undangan baru diterima setelah langkah ini, jalankan workflow yang sama sekali lagi. Tiket tidak akan dobel dan centang yang sudah ada tidak hilang. Yang diperbarui hanya nama dan penugasannya.

Kalau workflow gagal dengan pesan izin, buka Settings, Actions, General, Workflow permissions, pilih **Read and write permissions**, simpan, lalu ulangi.

## Bagian C: papan kerja seperti Trello

Bagian ini opsional karena dasbor sudah menampilkan persentase. Papan berguna untuk melihat siapa sedang mengerjakan apa.

1. Buka tab **Projects** di repo, klik **New project**, pilih **Board**, beri nama `Papan PKL`, klik **Create**.
2. Klik tanda tambah di kolom Todo, pilih **Add item from repository**, pilih repo ini, centang semua tiket, klik **Add selected items**.
3. Klik titik tiga di kanan atas, **Workflows**. Pastikan **Item closed** aktif, supaya tiket yang ditutup pindah ke kolom Done.
4. Masih di Workflows, buka **Auto-add to project**, klik Edit, pilih repo ini dengan filter `is:issue label:tiket`, lalu simpan.
5. Klik titik tiga, **Settings**, **Manage access**, undang kedua anggota dengan peran Write.

Cara memakainya: geser kartu ke **In Progress** saat mulai bekerja. Batasi satu orang satu kartu di kolom itu.

## Rutinitas ketua

| Kapan | Apa | Lama |
| --- | --- | --- |
| Setiap Senin | Buka dasbor, baca bagian Perlu perhatian, sapa anggota yang tiketnya telat | 10 menit |
| Setiap Jumat | Rapat: apa yang selesai, apa yang mentok, apa berikutnya | 30 menit |
| Setiap Minggu | Pastikan semua Pull Request pekan itu sudah digabung | 15 menit |
| Akhir bulan | Rapat evaluasi dan kirim logbook ke dosen | 1 jam |

Kalau ada anggota tertinggal lebih dari satu tiket, pindahkan satu tiket ke anggota lain lewat kolom Assignees, dan tulis alasannya di komentar. Persentase per orang tetap mengikuti pemilik awal tiket.

## Pemantauan cadangan

Kalau dasbor terlambat diperbarui, buka tab Issues, Milestones. Persentase per bulan di sana dihitung GitHub sendiri dari jumlah tiket yang sudah ditutup.

# Mulai dari nol

Untuk anggota yang belum pernah memakai GitHub atau MATLAB. Kerjakan berurutan, sekitar 2 jam di luar waktu unduh.

## Istilah yang akan sering muncul

| Istilah | Artinya, dengan contoh Google Docs |
| --- | --- |
| Repository atau repo | Folder proyek bersama di internet |
| Clone | Menyalin folder itu ke laptopmu, dan keduanya tetap terhubung |
| Commit | Menyimpan satu versi beserta catatan perubahannya |
| Push | Mengunggah commit dari laptop ke GitHub |
| Pull | Mengunduh perubahan terbaru teman |
| Branch | Salinan kerja pribadi, supaya pekerjaan setengah jadi tidak mengganggu teman |
| Pull Request atau PR | Permintaan agar hasil di branch digabung ke versi utama setelah diperiksa teman |
| Issue atau tiket | Kartu tugas berisi langkah yang bisa dicentang |

## Langkah 1: GitHub

1. Buka github.com, klik **Sign up**, buat akun. Pilih username yang pantas dilihat perusahaan.
2. Kirim username ke ketua, lalu terima undangan lewat email.
3. Buka repo, klik **Watch**, pilih **Participating and @mentions** supaya notifikasinya tidak berlebihan.

## Langkah 2: GitHub Desktop

1. Unduh dari desktop.github.com, pasang, login dengan akun GitHub.
2. Klik **File**, **Clone repository**, pilih repo ini.
3. Simpan di folder Documents. Hindari folder yang tersinkron iCloud atau OneDrive.
4. Klik **Clone**.

## Langkah 3: MATLAB

1. Buat akun di mathworks.com memakai email UB.
2. Buka My Account. Kalau ada lisensi universitas, klik unduh dan pasang.
3. Saat memilih produk, centang MATLAB, Statistics and Machine Learning Toolbox, Deep Learning Toolbox, dan Signal Processing Toolbox.
4. Tidak ada lisensi? Pakai matlab.mathworks.com (MATLAB Online basic), lalu kabari ketua.
5. Buka MATLAB, ketik `ver`, tekan Enter, periksa toolbox yang muncul.

## Langkah 4: buka proyek di MATLAB

1. Di MATLAB, klik ikon folder di bagian atas, pilih folder repo di Documents.
2. Folder `src`, `data`, dan `docs` akan terlihat di panel kiri.
3. Selalu jalankan kode dari folder utama ini, bukan dari dalam `src`, karena semua alamat berkas dihitung dari sini.

## Langkah 5: cari tugasmu

1. Buka tab **Issues** di repo.
2. Klik tiket dengan namamu dan tanggal paling awal.
3. Baca bagian Tujuan, lalu kerjakan langkahnya dari atas ke bawah.
4. Centang setiap langkah yang selesai langsung di halaman tiket. Dasbor ikut berubah.

# Cara kerja di GitHub

Setiap tiket mengikuti tujuh langkah yang sama.

## Mengerjakan satu tiket

1. **Ambil versi terbaru.** Buka GitHub Desktop, pastikan Current Branch adalah `main`, klik **Fetch origin**, lalu **Pull origin** kalau muncul.
2. **Buat branch.** Klik **Current Branch**, **New Branch**, beri nama kode tiket dan isi singkat, contoh `D-02-baca-dataset`.
3. **Kerjakan** di MATLAB sesuai langkah tiket. Centang langkah yang selesai di halaman tiket.
4. **Simpan versi.** Di GitHub Desktop, periksa daftar berkas yang berubah. Tulis ringkasan di kotak Summary, contoh `D-02 tambah fungsi loadUciHar`, klik **Commit**.
5. **Unggah.** Klik **Publish branch** atau **Push origin**.
6. **Minta diperiksa.** Klik **Create Pull Request**. Browser terbuka. Pada baris `Closes #`, tambahkan nomor tiket, contoh `Closes #6`. Pilih peninjau di kolom Reviewers, klik **Create pull request**.
7. **Isi logbook** di hari yang sama.

Setelah PR digabung, tiket tertutup sendiri dan progresnya menjadi 100%.

## Memeriksa pekerjaan teman

Anggota 2 memeriksa ketua, Anggota 3 memeriksa Anggota 2, dan ketua memeriksa Anggota 3. Dengan begitu setiap kode dipahami minimal dua orang.

1. Di GitHub Desktop, klik **Current Branch**, tab **Pull Requests**, pilih PR teman.
2. Jalankan kodenya di MATLAB, cocokkan dengan bagian Cara tahu sudah benar di tiket.
3. Di halaman PR, klik **Files changed**, **Review changes**.
4. Pilih **Approve** kalau sudah baik, atau **Request changes** dengan penjelasan.
5. Kalau disetujui, klik **Merge pull request**, **Confirm merge**, lalu **Delete branch**.

Usahakan memeriksa dalam 24 jam.

## Tiket tanpa kode

Untuk tiket seperti pendaftaran atau rekaman percobaan, tidak perlu PR. Unggah bukti di komentar tiket, minta peninjau memeriksa, lalu klik **Close issue**.

## Aturan tim

- Jangan bekerja langsung di `main`.
- Satu PR untuk satu tiket.
- Berkas `.mlx` dan `.mat` tidak bisa digabung otomatis, jadi hanya satu orang yang mengubahnya. `main.mlx` milik ketua.
- Jangan menulis NIM, nomor HP, alamat, atau kata sandi di repo, tiket, maupun komentar. Repo ini publik, jadi semuanya bisa dibaca siapa pun.
- Boleh memakai AI untuk belajar dan mencari kesalahan. Kode yang tidak bisa kamu jelaskan tidak boleh masuk, karena MathWorks menolak hasil AI yang tidak dipahami.

## Kalau ada masalah

| Masalah | Yang dilakukan |
| --- | --- |
| Muncul tulisan conflict | Berhenti, jangan memilih sembarangan. Kirim screenshot ke ketua |
| Terlanjur mengubah di `main` | Buat branch baru sekarang. GitHub Desktop akan menawarkan membawa perubahanmu |
| Push ditolak | Klik Fetch origin, Pull origin, lalu Push lagi |
| Berkas terlalu besar | Pastikan dataset lengkap tidak ikut. Batas GitHub 100 MB per berkas |
| Error di MATLAB | Salin pesan merah lengkap ke komentar tiket beserta baris kodenya |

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
| Januari | Protokol siap, posisi HP benar, gelombang 1 selesai: 18 rekaman (3 orang x 6 gerakan) | 31 Januari | S-02, S-04 |
| Februari, minggu 5 | Semua rekaman gelombang 1 lolos pemeriksaan mutu, yang rusak direkam ulang | 7 Februari | S-05 |
| Februari, minggu 6 | Gelombang 2 selesai di hari dan tempat berbeda, total 36 rekaman | 14 Februari | S-06 |
| Februari, minggu 8 | 3 rekaman campuran untuk demo, satu per orang | 28 Februari | S-08 |
| Maret | Tidak ada rekaman baru. Data dikunci supaya angka di README dan laporan tidak berubah | 1 Maret | K-09 |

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

Dasbor menghitung otomatis rekaman yang tercatat di metadata dan berkasnya ada. Mutu rekamannya tetap diperiksa di tiket S-05.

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

# Logbook

Prinsipnya: catat sedikit setiap hari, lalu biarkan GitHub menyusunnya setiap bulan.

## Setiap hari kerja: isi formulir, 3 menit

1. Buka tab **Issues**, klik **New issue**, pilih **Catatan harian logbook**.
2. Isi tanggal, jam mulai, jam selesai, kode tiket, kegiatan, hasil, kendala, dan bukti.
3. Klik **Create**. Judul dirapikan dan catatan tertutup sendiri, artinya sudah tersimpan.
4. Kalau ada komentar bahwa format tanggal atau jam salah, klik titik tiga di catatan, **Edit**, perbaiki, simpan.

Satu hari dengan dua sesi terpisah ditulis sebagai dua catatan. Satu sesi paling lama 12 jam.

## Cara menulis yang jelas

Rumusnya: kata kerja, objek, alat. Lalu hasilnya disebut dengan angka atau nama berkas.

| Bagian | Kurang jelas | Jelas |
| --- | --- | --- |
| Kegiatan | Ngoding | Menulis fungsi loadUciHar di MATLAB untuk membaca 9 sinyal mentah dari dataset |
| Hasil | Berhasil | Fungsi berjalan. Ukuran data latih 7352 x 128 x 9, sesuai dokumentasi dataset |
| Kendala | Error | Kolom pertama terbaca NaN karena ada spasi di awal baris. Diatasi dengan mengabaikan pemisah di awal |
| Bukti | (kosong) | Link Pull Request, atau screenshot |

Tulis yang benar terjadi. Percobaan gagal tetap kerja yang sah, dan justru menunjukkan proses belajar. Jangan mengisi beberapa hari sekaligus dari ingatan, karena waktu pengiriman tercatat di GitHub.

## Akhir bulan: susun logbook bulanan

| Bulan | Penyusun | Catatan harian ditutup | Logbook selesai |
| --- | --- | --- | --- |
| Januari | Ketua (K-04) | 30 Januari | 31 Januari |
| Februari | Anggota 2 (D-08) | 27 Februari | 28 Februari |
| Maret | Anggota 3 (S-11) | 25 Maret | 26 Maret |

1. **Kumpulkan.** Penyusun mengingatkan semua anggota melengkapi catatan harian.
2. **Rapat evaluasi 1 jam.** Buka dasbor, bahas tiket yang telat, lalu isi `logbook/evaluasi/2027-01.md` bersama. Ada empat pertanyaan yang tinggal dijawab.
3. **Jalankan.** Tab **Actions**, **3. Susun logbook bulanan**, **Run workflow**, pilih bulan, klik tombol hijau.
4. **Unduh.** Setelah centang hijau, hasilnya ada di folder `logbook` dalam bentuk MD, PDF, dan DOCX.
5. **Periksa.** Cek total jam, tanggal, dan kalimat yang belum jelas. Perbaiki lewat Edit di catatan aslinya, lalu jalankan ulang.
6. **Lengkapi.** Buka DOCX, tambahkan sampul kampus, NIM, dan nama dosen di Word.
7. **Kirim** ke dosen dan simpan versi bertanda tangan di Google Drive tim.

## Isi logbook yang dihasilkan

1. Rekap: hari kerja, total jam, dan tiket selesai per anggota
2. Catatan harian tiap anggota dalam tabel
3. Capaian tiket bulan itu
4. Evaluasi hasil rapat
5. Rencana bulan berikutnya
6. Kolom pengesahan ketua dan dosen

Kalau dosen punya format sendiri, tabelnya tinggal disalin dari DOCX ke format tersebut.

# Laporan akhir

Laporan akhir terdiri dari lima bab, lampiran, dan tiga logbook bulanan yang digabung otomatis.

## Sumber isi tiap bab

Hampir semua bahan sudah dibuat selama mengerjakan tiket. Penulis bab tinggal merangkainya menjadi cerita.

| Bab | Berkas | Penulis | Bahan |
| --- | --- | --- | --- |
| 1 Pendahuluan | `laporan/01-pendahuluan.md` | Ketua | Deskripsi proyek MathWorks, K-01 |
| 2 Tinjauan pustaka | `laporan/02-tinjauan-pustaka.md` | Anggota 2 | Paper UCI HAR, catatan Onramp |
| 3 Metode, model | `laporan/03-metode.md` | Ketua | K-03, K-05, K-06, `docs/percobaan-model.md` |
| 3 Metode, data | `laporan/03-metode.md` | Anggota 3 | S-02, S-03, S-07, protokol rekaman |
| 4 Hasil | `laporan/04-hasil.md` | Anggota 2 | D-04, D-06, D-07, berkas CSV dan gambar |
| 5 Penutup | `laporan/05-penutup.md` | Anggota 3 | Bab 1 dan Bab 4 |
| Lampiran | `laporan/06-lampiran.md` | Anggota 3 | Link repo, video, bukti submission |

## Langkah penyusunan

1. **16 sampai 21 Maret, tulis bab.** Buka berkas bab, ganti setiap tanda `[ISI: ...]` dengan isinya. Tanda itu berisi petunjuk apa yang harus ditulis.
2. **Ambil isi dari logbook.** Untuk Bab 3, baca kolom Kegiatan dari Januari ke Maret dan tulis ulang sebagai urutan proses. Untuk pembahasan di Bab 4, baca kolom Kendala, karena di sanalah cerita perbaikannya.
3. **26 Maret, selesaikan logbook Maret.**
4. **26 sampai 27 Maret, gabungkan.** Tab **Actions**, **4. Gabung laporan akhir**, **Run workflow**.
5. **Periksa ringkasannya.** Halaman hasil menampilkan jumlah tanda `[ISI: ...]` yang tersisa. Harus 0.
6. **Rapikan di Word.** Unduh `laporan/laporan-akhir.docx`, tambahkan sampul, halaman pengesahan, kata pengantar, nomor halaman, NIM, dan nama dosen.
7. **Baca silang.** Tiap anggota membaca seluruh laporan dan mencatat koreksi.
8. **28 Maret, kirim.** Tiga hari terakhir disisakan untuk revisi dosen.

## Pemeriksaan sebelum dikirim

- [ ] Setiap tujuan di Bab 1 dijawab di Bab 5
- [ ] Setiap angka di Bab 4 sama dengan README dan berkas CSV
- [ ] Setiap gambar punya nomor dan disebut di dalam teks
- [ ] Total jam di tiga logbook sama dengan yang ditulis di laporan
- [ ] Daftar pustaka memuat dataset UCI HAR
- [ ] Bantuan AI disebutkan sesuai kenyataan
- [ ] Sertifikat atau bukti submission terlampir

# Tiket Januari 2027

Setiap tiket ditutup dengan tiga langkah yang sama: hasil masuk GitHub atau bukti diunggah, peninjau menyetujui, dan logbook diisi. Ketiga langkah itu tercantum di setiap tiket di GitHub.

## K-01 Izin dosen, registrasi proyek, dan siapkan tim

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 4 Jan 2027 sampai **10 Jan 2027** (minggu 1) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | tidak ada, bisa langsung dikerjakan |
| **Platform** | Browser, akun MathWorks, akun GitHub, email |

### Tujuan

Proyek resmi terdaftar atas nama tim, dosen setuju, dan semua anggota bisa masuk ke repo ini.

### Langkah

- [ ] Minta persetujuan tertulis dosen (email atau WhatsApp yang bisa di-screenshot) bahwa proyek MathWorks nomor 232 dipakai untuk PKL bertiga
- [ ] Tanyakan ke dosen dan tulis ringkasan jawabannya di komentar tiket ini: format logbook, jumlah jam minimal, tenggat laporan, format laporan, dan apakah bukti submission bisa dipakai sementara kalau sertifikat belum terbit
- [ ] Buat akun MathWorks memakai email UB di mathworks.com
- [ ] Buka [halaman proyek 232](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/tree/main/projects/Human%20Motion%20Recognition%20Using%20IMUs), klik tautan register, isi formulir. Cukup ketua yang mendaftar
- [ ] Catat email yang dipakai mendaftar, karena email yang sama wajib dipakai saat submission
- [ ] Balas email konfirmasi MathWorks, tanyakan perkiraan lama review dan apakah ketiga anggota masing masing mendapat sertifikat
- [ ] Undang dua anggota sebagai kolaborator: Settings, Collaborators, Add people
- [ ] Setelah undangan diterima, jalankan ulang workflow "1. Siapkan tiket" di tab Actions supaya tiket otomatis ditugaskan
- [ ] Buat papan Projects mengikuti panduan papan (bab Persiapan ketua)
- [ ] Adakan rapat pertama 30 menit: jelaskan pembagian peran, cara mengisi logbook, dan jadwal rapat mingguan

### Cara tahu sudah benar

- [ ] Email konfirmasi registrasi dari MathWorks sudah diterima
- [ ] Ketiga nama muncul di Settings, Collaborators

### Yang dikumpulkan

Screenshot izin dosen dan email konfirmasi, diunggah sebagai komentar. Tutup dulu nomor HP dan alamat email di gambarnya.

## K-02 Latihan Pull Request dan jalankan contoh resmi 1D CNN

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 11 Jan 2027 sampai **17 Jan 2027** (minggu 2) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-01 |
| **Platform** | MATLAB, Deep Learning Toolbox, GitHub Desktop |

### Tujuan

Seluruh anggota pernah mengirim satu Pull Request, dan ketua sudah melihat 1D CNN bekerja pada contoh resmi sebelum memakainya di data sendiri.

### Langkah

- [ ] Selesaikan MATLAB Onramp kalau belum pernah
- [ ] Baca cara kerja di GitHub (bab Cara kerja di GitHub), lalu praktikkan: buat branch, ubah satu baris di `docs/tim.md`, kirim Pull Request
- [ ] Dampingi kedua anggota sampai masing masing berhasil mengirim satu Pull Request latihan
- [ ] Di MATLAB, jalankan perintah ini untuk membuka contoh resmi:

```matlab
web("https://www.mathworks.com/help/deeplearning/ug/sequence-classification-using-1-d-convolutions.html")
```

- [ ] Klik Open Live Script atau salin perintah `openExample` dari halaman itu, lalu jalankan per bagian tanpa mengubah kodenya
- [ ] Catat bentuk data yang dipakai contoh itu: ukuran satu sel data, tipe label, dan fungsi training
- [ ] Tulis dengan kalimat sendiri apa tugas setiap layer, simpan di `docs/catatan-cnn.md`

### Cara tahu sudah benar

- [ ] Contoh resmi selesai training dan menampilkan akurasi
- [ ] Ada tiga Pull Request latihan yang sudah digabung, satu dari tiap anggota

### Yang dikumpulkan

`docs/catatan-cnn.md` lewat Pull Request.

## K-03 Siapkan data untuk deep learning

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 18 Jan 2027 sampai **24 Jan 2027** (minggu 3) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | D-02, K-02 |
| **Platform** | MATLAB, Deep Learning Toolbox |

### Tujuan

Mengubah data menjadi bentuk yang diterima jaringan, dan menyisihkan orang tertentu sebagai data validasi.

Analogi: validasi itu seperti soal tryout. Kalau soal tryout sudah pernah dibahas saat latihan, nilainya tidak bisa dipercaya. Karena itu pemisahannya per orang, bukan acak per potongan.

### Langkah

- [ ] Buat `src/toSequenceCells.m`:

```matlab
function X = toSequenceCells(signals)
% N x 128 x C menjadi cell N x 1, tiap sel 128 x C (waktu x kanal)
    X = squeeze(num2cell(permute(signals, [2 3 1]), [1 2]));
end
```

- [ ] Buat `src/siapkanDataDL.m`:

```matlab
function d = siapkanDataDL(rootDir, kanal)
% kanal 4:9 = gyro xyz dan total_acc xyz, yaitu yang tersedia di HP
    train = loadUciHar(rootDir, "train");
    test  = loadUciHar(rootDir, "test");
    X = toSequenceCells(train.signals(:,:,kanal));

    orang = unique(train.subjects);
    isVal = ismember(train.subjects, orang(end-3:end));   % 4 orang untuk validasi
    d.XTrain = X(~isVal);   d.TTrain = train.labels(~isVal);
    d.XVal   = X(isVal);    d.TVal   = train.labels(isVal);
    d.XTest  = toSequenceCells(test.signals(:,:,kanal));
    d.TTest  = test.labels;
end
```

- [ ] Uji:

```matlab
addpath("src")
d = siapkanDataDL("UCI HAR Dataset", 4:9);
size(d.XTrain{1})                       % harus 128 6
numel(d.XTrain) + numel(d.XVal)         % harus 7352
summary(d.TVal)                         % keenam aktivitas harus ada
```

### Cara tahu sudah benar

- [ ] Ukuran satu sel 128 x 6
- [ ] Jumlah data latih ditambah validasi sama dengan 7352

### Yang dikumpulkan

Dua fungsi di atas lewat Pull Request.

## K-04 Training percobaan pertama dan logbook Januari

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 25 Jan 2027 sampai **31 Jan 2027** (minggu 4) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-03 |
| **Platform** | MATLAB, Deep Learning Toolbox, GitHub Actions |

### Tujuan

Memastikan jaringan bisa dilatih dari awal sampai akhir memakai training singkat, dan logbook Januari selesai disusun.

### Langkah

- [ ] Buat `src/percobaanCnn.m` dan jalankan:

```matlab
addpath("src"); rng(1)
d = siapkanDataDL("UCI HAR Dataset", 4:9);
layers = [
    sequenceInputLayer(6, Normalization="zscore")
    convolution1dLayer(5, 32, Padding="causal")
    reluLayer
    globalAveragePooling1dLayer
    fullyConnectedLayer(6)
    softmaxLayer];
options = trainingOptions("adam", MaxEpochs=3, MiniBatchSize=64, ...
    ValidationData={d.XVal, d.TVal}, Metrics="accuracy", ...
    Plots="training-progress", Verbose=false);
tic
net = trainnet(d.XTrain, d.TTrain, layers, "crossentropy", options);
toc
```

- [ ] Catat lama training dan akurasi validasi di komentar tiket
- [ ] Hitung perkiraan waktu untuk 30 epoch: lama training dibagi 3 lalu dikali 30
- [ ] Ingatkan anggota melengkapi catatan harian paling lambat 30 Januari
- [ ] Pimpin rapat evaluasi bulan, isi `logbook/evaluasi/2027-01.md` bersama
- [ ] Jalankan workflow "3. Susun logbook bulanan", pilih 2027-01, ikuti panduan logbook (bab Logbook)
- [ ] Baca hasil PDF, perbaiki catatan yang kurang jelas, jalankan ulang bila perlu
- [ ] Kirim logbook Januari ke dosen

### Cara tahu sudah benar

- [ ] Akurasi validasi jauh di atas 17%, yaitu nilai tebakan acak untuk 6 kelas
- [ ] PDF logbook Januari memuat catatan ketiga anggota

### Yang dikumpulkan

`src/percobaanCnn.m`, screenshot grafik training, dan PDF logbook Januari di folder `logbook`.

## D-01 Siapkan laptop dan unduh dataset UCI HAR

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 4 Jan 2027 sampai **10 Jan 2027** (minggu 1) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | tidak ada, bisa langsung dikerjakan |
| **Platform** | MATLAB, GitHub Desktop, browser |

### Tujuan

Laptop siap dipakai dan dataset sudah terbuka di komputer. Dataset ini berisi rekaman gerak 30 orang yang sudah diberi label, dan dipakai untuk mengajari model.

### Langkah

- [ ] Ikuti persiapan anggota (bab Mulai dari nol) sampai selesai: akun GitHub, GitHub Desktop, akun MathWorks, MATLAB
- [ ] Di MATLAB, ketik `ver` lalu Enter. Pastikan muncul Statistics and Machine Learning Toolbox
- [ ] Selesaikan kursus gratis MATLAB Onramp di matlabacademy.mathworks.com (sekitar 2 jam)
- [ ] Unduh dataset dari [halaman UCI HAR](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones)
- [ ] Ekstrak dua kali, karena ada zip di dalam zip
- [ ] Pindahkan folder `UCI HAR Dataset` ke dalam folder repo di laptop
- [ ] Buka GitHub Desktop. Folder dataset tidak boleh muncul di daftar perubahan, karena sudah diabaikan lewat `.gitignore`
- [ ] Buka `README.txt` dan `activity_labels.txt` di folder dataset, cocokkan urutan label 1 sampai 6 dengan tabel di panduan teknis (`docs/06-panduan-teknis.md` di repo)

### Cara tahu sudah benar

- [ ] Di folder `UCI HAR Dataset/train/Inertial Signals` ada 9 berkas
- [ ] GitHub Desktop tidak menampilkan berkas dataset sama sekali

### Yang dikumpulkan

Screenshot hasil `ver` dan isi folder dataset, sebagai komentar tiket.

## D-02 Tulis fungsi pembaca dataset

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 11 Jan 2027 sampai **17 Jan 2027** (minggu 2) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | D-01 |
| **Platform** | MATLAB |

### Tujuan

Satu fungsi yang memuat seluruh dataset. Semua anggota memakai fungsi ini, jadi tidak ada yang membaca berkas dengan cara berbeda.

### Langkah

- [ ] Buat branch baru bernama `D-02-baca-dataset` di GitHub Desktop
- [ ] Di MATLAB, klik New Script, ketik kode ini, simpan sebagai `src/loadUciHar.m`:

```matlab
function data = loadUciHar(rootDir, split)
% Memuat UCI HAR. split = "train" atau "test".
    baca = @(f) readmatrix(f, FileType="text", Delimiter=" ", ...
        ConsecutiveDelimitersRule="join", LeadingDelimitersRule="ignore");
    folder = fullfile(rootDir, split);
    data.features = baca(fullfile(folder, "X_" + split + ".txt"));
    y             = baca(fullfile(folder, "y_" + split + ".txt"));
    data.subjects = baca(fullfile(folder, "subject_" + split + ".txt"));

    nama = ["WALKING","WALKING_UPSTAIRS","WALKING_DOWNSTAIRS", ...
            "SITTING","STANDING","LAYING"];
    data.labels = categorical(y, 1:6, nama);

    kanal = ["body_acc_x","body_acc_y","body_acc_z", ...
             "body_gyro_x","body_gyro_y","body_gyro_z", ...
             "total_acc_x","total_acc_y","total_acc_z"];
    data.signals = zeros(numel(y), 128, numel(kanal));
    for k = 1:numel(kanal)
        berkas = fullfile(folder, "Inertial Signals", kanal(k) + "_" + split + ".txt");
        data.signals(:,:,k) = baca(berkas);
    end
end
```

- [ ] Uji di Command Window, dari folder utama repo:

```matlab
addpath("src")
train = loadUciHar("UCI HAR Dataset", "train");
test  = loadUciHar("UCI HAR Dataset", "test");
size(train.features)   % harus 7352 561
size(train.signals)    % harus 7352 128 9
size(test.signals)     % harus 2947 128 9
any(isnan(train.signals), "all")   % harus 0
```

- [ ] Tambahkan komentar dengan kata katamu sendiri pada baris yang menurutmu sulit
- [ ] Jelaskan kode ini ke satu anggota lain lewat telepon atau tatap muka, sekitar 5 menit

### Cara tahu sudah benar

- [ ] Ketiga ukuran di atas sama persis
- [ ] Tidak ada NaN

### Yang dikumpulkan

`src/loadUciHar.m` lewat Pull Request, dengan screenshot hasil uji.

## D-03 Lihat dan pahami datanya

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 18 Jan 2027 sampai **24 Jan 2027** (minggu 3) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | D-02 |
| **Platform** | MATLAB |

### Tujuan

Gambar yang menunjukkan bentuk sinyal tiap aktivitas, dan jawaban sumbu mana yang membawa gravitasi. Jawaban ini menentukan cara memasang HP di tiket S-02.

### Langkah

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
- [ ] Beri tahu penanggung jawab S-02 hasilnya di hari yang sama
- [ ] Tulis 3 sampai 5 kalimat pengamatan: aktivitas mana yang sinyalnya paling mirip, dan kenapa

### Cara tahu sudah benar

- [ ] Dua gambar tersimpan di `laporan/gambar`
- [ ] Sinyal berjalan terlihat bergelombang, sinyal duduk terlihat hampir datar

### Yang dikumpulkan

`src/eksplorasi.m`, dua gambar, dan jawaban di komentar.

## D-04 Baseline ML klasik dengan 561 fitur

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 25 Jan 2027 sampai **31 Jan 2027** (minggu 4) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | D-02 |
| **Platform** | MATLAB, Statistics and Machine Learning Toolbox |

### Tujuan

Angka patokan dari model sederhana. Tanpa patokan, kita tidak tahu apakah deep learning memang lebih baik.

### Langkah

- [ ] Selesaikan Machine Learning Onramp (sekitar 2 jam)
- [ ] Buat `src/baseline561.m`:

```matlab
addpath("src"); rng(1)
train = loadUciHar("UCI HAR Dataset", "train");
test  = loadUciHar("UCI HAR Dataset", "test");
Xtr = train.features;  ytr = train.labels;

model = {fitcknn(Xtr, ytr, NumNeighbors=5, Standardize=true), ...
         fitcecoc(Xtr, ytr, Learners=templateSVM(KernelFunction="linear", Standardize=true)), ...
         fitcensemble(Xtr, ytr, Method="Bag", NumLearningCycles=100)};
nama = ["KNN"; "SVM linear"; "Bagged trees"];
akurasi = zeros(3,1);
for i = 1:3
    tebak = predict(model{i}, test.features);
    akurasi(i) = mean(tebak == test.labels);
    figure; confusionchart(test.labels, tebak, RowSummary="row-normalized");
    title(nama(i))
    exportgraphics(gcf, "laporan/gambar/cm-561-" + i + ".png", Resolution=200)
end
hasil = table(nama, akurasi)
writetable(hasil, "laporan/hasil-561.csv")
```

- [ ] Baca confusion matrix: baris adalah aktivitas sebenarnya, kolom adalah tebakan model
- [ ] Tulis di komentar: dua aktivitas yang paling sering tertukar dan dugaan penyebabnya

### Cara tahu sudah benar

- [ ] Ketiga akurasi muncul dan jauh di atas 17%
- [ ] Menjalankan ulang skrip menghasilkan angka yang sama

### Yang dikumpulkan

`src/baseline561.m`, `laporan/hasil-561.csv`, dan tiga gambar confusion matrix.

## S-01 Siapkan laptop dan coba rekam dengan MATLAB Mobile

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 4 Jan 2027 sampai **10 Jan 2027** (minggu 1) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | tidak ada, bisa langsung dikerjakan |
| **Platform** | MATLAB, MATLAB Mobile di HP, MATLAB Drive, GitHub Desktop |

### Tujuan

HP bisa merekam gerakan dan hasilnya bisa dibuka di laptop. HP adalah hardware utama proyek ini, karena sensor IMU sudah ada di dalamnya.

### Langkah

- [ ] Ikuti persiapan anggota (bab Mulai dari nol) sampai selesai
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

- [ ] Tulis nama variabel dan nama kolom yang muncul di komentar tiket, karena dipakai di tiket S-03

### Cara tahu sudah benar

- [ ] Ada variabel `Acceleration` dan `AngularVelocity`
- [ ] Saat HP telentang di meja, nilai Z percepatan sekitar 9,8

### Yang dikumpulkan

Screenshot hasil `whos` dan `head` sebagai komentar tiket.

## S-02 Buat protokol rekaman dan tentukan posisi HP

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 11 Jan 2027 sampai **17 Jan 2027** (minggu 2) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | S-01 |
| **Platform** | MATLAB Mobile, strap pinggang, MATLAB |

### Tujuan

Aturan rekaman yang sama untuk ketiga anggota. Kalau posisi HP berubah ubah, model akan salah menebak walaupun modelnya bagus.

### Langkah

- [ ] Siapkan strap atau tas pinggang yang menahan HP dengan kuat
- [ ] Pasang HP di pinggang dengan posisi miring (landscape), layar menghadap keluar
- [ ] Berdiri diam 20 detik sambil merekam, lalu lihat rata rata tiap sumbu:

```matlab
S = load("sensorlog_berdiri.mat");
mean(S.Acceleration{:,:}) / 9.80665     % tiga angka: x, y, z dalam satuan g
```

- [ ] Putar HP sampai pola angkanya mirip dataset. Dataset UCI HAR punya gravitasi di sumbu x saat berdiri, jadi angka pertama harus mendekati +1 dan dua angka lain mendekati 0. Cocokkan lagi dengan temuan tiket D-03
- [ ] Foto posisi HP yang benar tanpa memperlihatkan wajah, simpan sebagai `docs/gambar/posisi-hp.jpg`
- [ ] Baca target data dan saran gerakan (bab Target pengambilan data dan saran gerakan), pakai sebagai dasar protokol
- [ ] Tulis `docs/protokol-rekaman.md` berisi: foto posisi, pengaturan aplikasi, urutan rekam, aturan nama berkas, dan aturan keselamatan
- [ ] Pakai urutan rekam ini: tekan Start, pasang HP, diam 5 detik, lakukan aktivitas 60 detik, diam 5 detik, tekan Stop
- [ ] Pakai nama berkas ini: `P1_WALKING_s1.mat` artinya Anggota 1, berjalan, sesi 1
- [ ] Tulis aturan keselamatan: tangga dilalui pelan, satu tangan memegang pegangan, tidak merekam sendirian di tangga

### Cara tahu sudah benar

- [ ] Saat berdiri, angka x berada di antara 0,9 dan 1,1
- [ ] Anggota lain bisa mengikuti protokol tanpa bertanya

### Yang dikumpulkan

`docs/protokol-rekaman.md` dan foto lewat Pull Request.

## S-03 Ubah rekaman HP menjadi format dataset

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 18 Jan 2027 sampai **24 Jan 2027** (minggu 3) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | S-02 |
| **Platform** | MATLAB |

### Tujuan

Fungsi penerjemah: rekaman HP masuk, potongan 128 x 6 keluar, dengan satuan dan urutan yang sama seperti dataset. Ini jembatan antara hardware dan model.

### Langkah

- [ ] Buat `src/preprocessPhoneLog.m`:

```matlab
function X = preprocessPhoneLog(matFile, R)
% Rekaman MATLAB Mobile menjadi cell berisi window 128 x 6.
% Kolom 1:3 gyro xyz (rad/s), kolom 4:6 percepatan xyz (g).
% R = matriks 3x3 untuk membetulkan arah sumbu, bawaan: tidak diubah.
    if nargin < 2, R = eye(3); end
    S = load(matFile);
    assert(isfield(S,"Acceleration") && isfield(S,"AngularVelocity"), ...
        "Berkas harus berisi Acceleration dan AngularVelocity.")

    tt = synchronize(rapikan(S.AngularVelocity), rapikan(S.Acceleration), ...
        "regular", "linear", SampleRate=50);
    M = rmmissing(tt{:,:});
    M(:,1:3) = M(:,1:3) * R';
    M(:,4:6) = M(:,4:6) * R' / 9.80665;      % m/s^2 menjadi g

    buang = 5 * 50;                          % 5 detik awal dan akhir
    M = M(buang+1:end-buang, :);
    panjang = 128;  langkah = 64;            % 2,56 detik, overlap 50%
    n = floor((size(M,1) - panjang) / langkah) + 1;
    assert(n >= 1, "Rekaman terlalu pendek, minimal sekitar 15 detik.")
    X = cell(n, 1);
    for i = 1:n
        awal = (i-1)*langkah + 1;
        X{i} = M(awal:awal+panjang-1, :);
    end
end

function tt = rapikan(tt)
% Urutkan waktu dan buang waktu kembar
    tt = sortrows(tt);
    [~, unik] = unique(tt.Properties.RowTimes);
    tt = tt(unik, :);
end
```

- [ ] Uji dengan rekaman berdiri dari tiket S-02:

```matlab
addpath("src")
X = preprocessPhoneLog("sensorlog_berdiri.mat");
size(X{1})          % harus 128 6
mean(X{1})          % kolom 4 mendekati 1, kolom lain mendekati 0
```

- [ ] Kalau nama variabel di HP kamu berbeda, sesuaikan dan tulis perubahannya di komentar
- [ ] Jelaskan ke anggota lain: kenapa percepatan dibagi 9,80665 dan kenapa 5 detik awal dibuang

### Cara tahu sudah benar

- [ ] Ukuran potongan 128 x 6
- [ ] Rata rata percepatan total sekitar 1 g: `norm(mean(X{1}(:,4:6)))`

### Yang dikumpulkan

`src/preprocessPhoneLog.m` lewat Pull Request, dengan screenshot hasil uji.

## S-04 Rekam data gelombang 1 dari tiga orang

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 25 Jan 2027 sampai **31 Jan 2027** (minggu 4) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | S-02, S-03 |
| **Platform** | MATLAB Mobile, strap pinggang, MATLAB Drive |

### Tujuan

18 rekaman: 3 orang x 6 aktivitas x 1 sesi. Semua anggota ikut direkam, supaya data berasal dari orang yang berbeda.

### Langkah

- [ ] Baca cara melakukan tiap gerakan di target data dan saran gerakan (bab Target pengambilan data dan saran gerakan)
- [ ] Jadwalkan satu hari merekam bersama, sekitar 2 jam
- [ ] Minta izin lisan kedua anggota bahwa data geraknya akan masuk repo publik dengan nama samaran P1, P2, P3
- [ ] Periksa Sample Rate 50 Hz dan Position mati di setiap HP
- [ ] Rekam WALKING, SITTING, STANDING, LAYING masing masing 60 detik
- [ ] Rekam WALKING_UPSTAIRS dan WALKING_DOWNSTAIRS minimal 30 detik per rekaman. Tangganya pendek? Berhentilah di atas dan buat rekaman baru, jangan berputar di tengah rekaman
- [ ] Unduh semua berkas, ganti nama mengikuti protokol, simpan di `data/rekaman`
- [ ] Isi `data/metadata_rekaman.csv` memakai Excel atau Google Sheets, satu baris per berkas, dengan kolom persis seperti ini:

```
file,aktivitas,orang,sesi,catatan
P1_WALKING_s1.mat,WALKING,P1,1,lantai keramik
P1_SITTING_s1.mat,SITTING,P1,1,kursi kantor
```

- [ ] Uji tiap berkas dengan `preprocessPhoneLog`. Yang gagal direkam ulang di hari yang sama

### Cara tahu sudah benar

- [ ] Ada 18 berkas dan 18 baris metadata
- [ ] Semua berkas lolos `preprocessPhoneLog` tanpa error
- [ ] Setelah Pull Request digabung, dasbor menampilkan capaian data 18 dari 36

### Yang dikumpulkan

Berkas rekaman dan metadata lewat Pull Request.

# Tiket Februari 2027

Penutup setiap tiket sama seperti bulan Januari.

## K-05 Latih 1D CNN penuh

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 1 Feb 2027 sampai **7 Feb 2027** (minggu 5) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-04 |
| **Platform** | MATLAB, Deep Learning Toolbox |

### Tujuan

Model 1D CNN pertama yang layak dipakai, dilatih dari 6 kanal yang sama dengan sensor HP.

### Langkah

- [ ] Selesaikan Deep Learning Onramp
- [ ] Kalau tidak ada lisensi kampus, aktifkan trial MATLAB 30 hari sekarang dan catat tanggal habisnya di komentar
- [ ] Buat `src/trainCnn.m`:

```matlab
function [net, classNames, info] = trainCnn(d, maxEpochs)
% d berasal dari siapkanDataDL
    rng(1)
    classNames = categories(d.TTrain);
    C = size(d.XTrain{1}, 2);
    layers = [
        sequenceInputLayer(C, Normalization="zscore")
        convolution1dLayer(5, 32, Padding="causal")
        reluLayer
        layerNormalizationLayer
        convolution1dLayer(5, 64, Padding="causal")
        reluLayer
        layerNormalizationLayer
        globalAveragePooling1dLayer
        fullyConnectedLayer(numel(classNames))
        softmaxLayer];
    options = trainingOptions("adam", MaxEpochs=maxEpochs, MiniBatchSize=64, ...
        InitialLearnRate=0.001, Shuffle="every-epoch", ...
        ValidationData={d.XVal, d.TVal}, Metrics="accuracy", ...
        Plots="training-progress", Verbose=false);
    [net, info] = trainnet(d.XTrain, d.TTrain, layers, "crossentropy", options);
end
```

- [ ] Latih dan simpan:

```matlab
addpath("src")
kanalDipakai = 4:9;
d = siapkanDataDL("UCI HAR Dataset", kanalDipakai);
[net, classNames] = trainCnn(d, 30);
YTest = scores2label(minibatchpredict(net, d.XTest), classNames);
akurasiTes = mean(YTest == d.TTest)
save("models/cnn1d_6kanal.mat", "net", "classNames", "kanalDipakai")
```

- [ ] Simpan grafik training ke `laporan/gambar/training-cnn.png`
- [ ] Tulis hasil di tabel percobaan `docs/percobaan-model.md`: tanggal, model, kanal, epoch, akurasi validasi, akurasi tes

### Cara tahu sudah benar

- [ ] Berkas `models/cnn1d_6kanal.mat` bisa dimuat ulang dan memberi akurasi yang sama
- [ ] Akurasi validasi dan akurasi latih tidak terpaut jauh. Kalau jauh, model terlalu menghafal

### Yang dikumpulkan

`src/trainCnn.m`, model, dan tabel percobaan.

## K-06 Bandingkan CNN dengan BiLSTM dan pilih model final

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 8 Feb 2027 sampai **14 Feb 2027** (minggu 6) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-05, D-06 |
| **Platform** | MATLAB, Deep Learning Toolbox |

### Tujuan

Satu model final yang dipilih berdasarkan angka, bukan perasaan.

### Langkah

- [ ] Latih BiLSTM dengan data yang sama. Salin `trainCnn.m` menjadi `src/trainBilstm.m` dan ganti bagian layers:

```matlab
layers = [
    sequenceInputLayer(C, Normalization="zscore")
    bilstmLayer(100, OutputMode="last")
    dropoutLayer(0.3)
    fullyConnectedLayer(numel(classNames))
    softmaxLayer];
```

- [ ] Coba dua perubahan pada CNN, satu per satu: jumlah filter 64 dan 128, lalu learning rate 0.0005
- [ ] Catat semua percobaan di `docs/percobaan-model.md`, termasuk yang hasilnya jelek
- [ ] Pilih model dari akurasi validasi, bukan akurasi tes. Data tes hanya dibuka sekali di akhir supaya hasilnya jujur
- [ ] Nilai model terpilih dengan `evaluateModel` dari tiket D-06
- [ ] Simpan model final di `models/cnn1d_6kanal.mat`, tulis alasan pemilihan dalam 3 kalimat

### Cara tahu sudah benar

- [ ] Tabel percobaan memuat minimal 4 baris
- [ ] Model final bisa dimuat di laptop anggota lain

### Yang dikumpulkan

`src/trainBilstm.m`, model final, tabel percobaan.

## K-07 Uji model deep learning pada data HP

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 15 Feb 2027 sampai **21 Feb 2027** (minggu 7) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-06, S-06 |
| **Platform** | MATLAB |

### Tujuan

Mengetahui apakah model yang belajar dari dataset bisa mengenali gerakan kita sendiri. Ini bagian yang disebut langsung di deskripsi proyek MathWorks.

### Langkah

- [ ] Jalankan:

```matlab
addpath("src")
load("models/cnn1d_6kanal.mat", "net", "classNames")
prediktor = @(X) scores2label(minibatchpredict(net, X), classNames);
T = ujiRekaman(prediktor);
groupsummary(T, "aktivitas", "mean", "akurasi")
writetable(T, "laporan/hp-cnn-awal.csv")
```

- [ ] Tulis aktivitas yang paling baik dan paling buruk
- [ ] Bahas dengan penanggung jawab S-07 apakah penyebabnya arah sumbu
- [ ] Setelah matriks R dari S-07 siap, ulangi dengan `ujiRekaman(prediktor, R)` dan simpan `laporan/hp-cnn-akhir.csv`
- [ ] Laporkan angka sesi 2 sebagai hasil utama, sesuai aturan di protokol
- [ ] Kalau masih jelek, tulis apa adanya. Penurunan yang dijelaskan dengan baik tetap bernilai

### Cara tahu sudah benar

- [ ] Ada angka sebelum dan sesudah perbaikan arah sumbu
- [ ] Tidak ada rekaman yang dihapus hanya karena hasilnya jelek

### Yang dikumpulkan

Dua tabel hasil dan ringkasan 5 kalimat.

## K-08 Rakit main.mlx yang jalan sekali klik

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 22 Feb 2027 sampai **28 Feb 2027** (minggu 8) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-07, D-08 |
| **Platform** | MATLAB Live Editor |

### Tujuan

Reviewer membuka satu berkas, menekan Run, dan langsung melihat hasil tanpa mengubah kode.

### Langkah

- [ ] Tunggu `data/sample/uci_sample.mat` dari D-08, targetnya Rabu 24 Februari
- [ ] Di MATLAB pilih New, Live Script, simpan sebagai `main.mlx` di folder utama
- [ ] Isi dengan:

```matlab
%% 1. Persiapan
addpath("src")
load("models/cnn1d_6kanal.mat", "net", "classNames")
load("models/rotasi.mat", "R")
prediktor = @(X) scores2label(minibatchpredict(net, X), classNames);

%% 2. Demo pada sampel dataset
S = load("data/sample/uci_sample.mat");
[ringkasan, akurasi] = evaluateModel(S.TSample, prediktor(S.XSample), "Sampel UCI HAR")

%% 3. Demo pada rekaman HP
X = preprocessPhoneLog("data/rekaman/P1_WALKING_s2.mat", R);
plotTimeline(prediktor(X), "Rekaman HP: berjalan")
```

- [ ] Tambahkan teks penjelasan berbahasa Inggris di antara bagian, karena reviewernya internasional
- [ ] Tutup MATLAB, buka lagi, tekan Run dari keadaan kosong
- [ ] Minta satu anggota menjalankannya di laptopnya
- [ ] Hanya ketua yang mengubah `main.mlx`, karena berkas ini tidak bisa digabung otomatis oleh Git

### Cara tahu sudah benar

- [ ] Berjalan tanpa error dari keadaan kosong, tanpa dataset lengkap
- [ ] Selesai kurang dari 2 menit

### Yang dikumpulkan

`main.mlx` lewat Pull Request.

## D-05 Buat fitur sendiri dari sinyal mentah

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 1 Feb 2027 sampai **7 Feb 2027** (minggu 5) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | D-04 |
| **Platform** | MATLAB, Statistics and Machine Learning Toolbox |

### Tujuan

Model klasik yang bisa dipakai di data HP. Rekaman HP tidak punya 561 fitur siap pakai, jadi fiturnya harus kita hitung sendiri.

### Langkah

- [ ] Buat `src/extractFeatures.m`:

```matlab
function F = extractFeatures(signals)
% N x 128 x C menjadi N x 4C: rata rata, simpangan baku, RMS, rentang
    N = size(signals, 1);
    ringkas = @(A) reshape(A, N, []);
    F = [ringkas(mean(signals, 2)), ringkas(std(signals, 0, 2)), ...
         ringkas(sqrt(mean(signals.^2, 2))), ...
         ringkas(max(signals, [], 2) - min(signals, [], 2))];
end
```

- [ ] Latih dan simpan:

```matlab
addpath("src"); rng(1)
train = loadUciHar("UCI HAR Dataset", "train");
test  = loadUciHar("UCI HAR Dataset", "test");
kanal = 4:9;
Ftr = extractFeatures(train.signals(:,:,kanal));
Fte = extractFeatures(test.signals(:,:,kanal));
size(Ftr)                                   % harus 7352 24
mdlFitur = compact(fitcensemble(Ftr, train.labels, Method="Bag", NumLearningCycles=100));
akurasi = mean(predict(mdlFitur, Fte) == test.labels)
save("models/ensemble_fitur.mat", "mdlFitur", "kanal")
```

- [ ] Bandingkan akurasinya dengan hasil 561 fitur di tiket D-04
- [ ] Coba tambah satu fitur pilihanmu, misalnya median atau energi. Catat apakah akurasi naik

### Cara tahu sudah benar

- [ ] Ukuran fitur 7352 x 24
- [ ] Ukuran berkas model di bawah 50 MB

### Yang dikumpulkan

`src/extractFeatures.m`, model, dan perbandingan akurasi di komentar.

## D-06 Buat alat penilai model

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 8 Feb 2027 sampai **14 Feb 2027** (minggu 6) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | D-05 |
| **Platform** | MATLAB |

### Tujuan

Satu fungsi penilai yang dipakai untuk semua model, supaya perbandingannya adil. Selesaikan fungsi ini paling lambat Rabu 10 Februari karena ditunggu tiket K-06.

Analogi: precision menjawab "dari semua yang ditebak berjalan, berapa yang benar berjalan". Recall menjawab "dari semua yang benar berjalan, berapa yang berhasil ditemukan".

### Langkah

- [ ] Buat `src/evaluateModel.m`:

```matlab
function [ringkasan, akurasi] = evaluateModel(yBenar, yTebak, judul)
    kelas = categories(yBenar);
    n = numel(kelas);
    C = zeros(n);
    for i = 1:n
        for j = 1:n
            C(i,j) = sum(yBenar == kelas{i} & yTebak == kelas{j});
        end
    end
    benar = diag(C);
    precision = benar ./ sum(C, 1)';
    recall    = benar ./ sum(C, 2);
    f1        = 2 * precision .* recall ./ (precision + recall);
    akurasi   = sum(benar) / numel(yBenar);
    ringkasan = table(string(kelas), precision, recall, f1, sum(C,2), ...
        VariableNames=["aktivitas","precision","recall","f1","jumlah"]);
    figure
    confusionchart(yBenar, yTebak, RowSummary="row-normalized");
    title(sprintf("%s, akurasi %.2f%%", judul, 100*akurasi))
end
```

- [ ] Uji dengan contoh kecil yang bisa dihitung tangan:

```matlab
a = categorical(["X";"X";"Y";"Y"]);
b = categorical(["X";"Y";"Y";"Y"]);
[r, ak] = evaluateModel(a, b, "Uji")    % akurasi 0.75, recall X 0.5, precision Y 0.6667
```

- [ ] Nilai model `ensemble_fitur` pada data tes, simpan gambar ke `laporan/gambar/cm-ensemble.png`
- [ ] Tulis arti hasilnya dalam bahasa awam, 3 sampai 5 kalimat

### Cara tahu sudah benar

- [ ] Hasil contoh kecil sama dengan hitungan tangan

### Yang dikumpulkan

`src/evaluateModel.m`, gambar, dan penjelasan.

## D-07 Uji model klasik pada data HP dan buat tabel banding

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 15 Feb 2027 sampai **21 Feb 2027** (minggu 7) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | D-06, S-06 |
| **Platform** | MATLAB |

### Tujuan

Tabel yang membandingkan ML klasik dan deep learning, di dataset dan di data HP.

### Langkah

- [ ] Jalankan model klasik pada rekaman HP:

```matlab
addpath("src")
load("models/ensemble_fitur.mat", "mdlFitur")
keTensor  = @(X) permute(cat(3, X{:}), [3 1 2]);          % cell menjadi N x 128 x 6
prediktor = @(X) predict(mdlFitur, extractFeatures(keTensor(X)));
T = ujiRekaman(prediktor);
groupsummary(T, "aktivitas", "mean", "akurasi")
writetable(T, "laporan/hp-ensemble-awal.csv")
```

- [ ] Setelah matriks R dari S-07 siap, ulangi dengan `ujiRekaman(prediktor, R)`, simpan `laporan/hp-ensemble-akhir.csv`
- [ ] Ukur kecepatan kedua model dengan `timeit` untuk 1 window
- [ ] Susun `laporan/perbandingan.csv` dengan kolom: model, akurasi dataset, akurasi HP sesi 2, ukuran berkas, waktu per window
- [ ] Buat satu diagram batang dari tabel itu, simpan di `laporan/gambar/perbandingan.png`

### Cara tahu sudah benar

- [ ] Kedua model diuji pada rekaman yang sama persis
- [ ] Setiap angka di tabel bisa dilacak ke berkas CSV

### Yang dikumpulkan

Tabel, diagram, dan kesimpulan 3 kalimat.

## D-08 Sampel data, tes otomatis, dan logbook Februari

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 22 Feb 2027 sampai **28 Feb 2027** (minggu 8) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | D-07, K-06 |
| **Platform** | MATLAB, GitHub Actions |

### Tujuan

Sampel kecil untuk demo, satu tes cepat LULUS atau GAGAL, dan logbook Februari selesai.

### Langkah

- [ ] Buat sampel paling lambat Rabu 24 Februari, karena ditunggu K-08:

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

### Cara tahu sudah benar

- [ ] Tes menampilkan LULUS di dua laptop berbeda
- [ ] PDF logbook Februari lengkap

### Yang dikumpulkan

Sampel, tes, dan logbook Februari.

## S-05 Periksa mutu rekaman dan buat penguji otomatis

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 1 Feb 2027 sampai **7 Feb 2027** (minggu 5) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | S-04 |
| **Platform** | MATLAB |

### Tujuan

Rekaman rusak ketahuan sebelum dipakai, dan ada satu fungsi untuk menguji model apa pun pada semua rekaman.

### Langkah

- [ ] Buat `src/cekRekaman.m`:

```matlab
addpath("src")
meta = readtable("data/metadata_rekaman.csv", TextType="string");
n = height(meta);
[jumlahWindow, gravitasi, sumbuX, getar] = deal(nan(n,1));
for i = 1:n
    X = preprocessPhoneLog(fullfile("data/rekaman", meta.file(i)));
    M = vertcat(X{:});
    jumlahWindow(i) = numel(X);
    gravitasi(i) = norm(mean(M(:,4:6)));   % harus sekitar 1
    sumbuX(i)    = mean(M(:,4));           % sekitar 1 saat tegak
    getar(i)     = mean(std(M(:,4:6)));    % kecil saat diam
end
cek = [meta(:,["file","aktivitas"]), table(jumlahWindow, gravitasi, sumbuX, getar)]
writetable(cek, "laporan/cek-rekaman.csv")
```

- [ ] Tandai rekaman yang janggal: gravitasi jauh dari 1, atau SITTING yang getarnya besar
- [ ] Rekam ulang yang janggal
- [ ] Buat `src/ujiRekaman.m`:

```matlab
function [T, tebakan] = ujiRekaman(prediktor, R)
% prediktor: fungsi yang menerima cell window dan mengembalikan label
    if nargin < 2, R = eye(3); end
    meta = readtable("data/metadata_rekaman.csv", TextType="string");
    akurasi = zeros(height(meta), 1);
    tebakan = cell(height(meta), 1);
    for i = 1:height(meta)
        X = preprocessPhoneLog(fullfile("data/rekaman", meta.file(i)), R);
        tebakan{i} = prediktor(X);
        akurasi(i) = mean(tebakan{i} == meta.aktivitas(i));
    end
    T = [meta, table(akurasi)];
end
```

- [ ] Uji sementara dengan penebak palsu yang selalu menjawab WALKING:

```matlab
palsu = @(X) repmat(categorical("WALKING"), numel(X), 1);
ujiRekaman(palsu)      % WALKING bernilai 1, aktivitas lain bernilai 0
```

### Cara tahu sudah benar

- [ ] Penebak palsu memberi 1 untuk WALKING dan 0 untuk lainnya
- [ ] Semua rekaman punya gravitasi antara 0,9 dan 1,1

### Yang dikumpulkan

Dua berkas kode dan `laporan/cek-rekaman.csv`.

## S-06 Rekam data gelombang 2

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 8 Feb 2027 sampai **14 Feb 2027** (minggu 6) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | S-05 |
| **Platform** | MATLAB Mobile, strap pinggang, MATLAB |

### Tujuan

18 rekaman tambahan di hari berbeda, sehingga total 36. Hari berbeda membuat datanya lebih mirip pemakaian nyata.

### Langkah

- [ ] Baca hasil pemeriksaan S-05, tulis dua hal yang diperbaiki dari gelombang 1
- [ ] Jadwalkan rekaman. Bulan puasa diperkirakan mulai pekan ini, jadi pilih waktu yang nyaman bagi semua
- [ ] Rekam ulang 6 aktivitas untuk 3 orang, beri nama sesi `s2`
- [ ] Pakai tempat berbeda kalau bisa, misalnya lantai lain atau tangga lain, dan tulis di kolom catatan
- [ ] Tambahkan 18 baris ke metadata
- [ ] Jalankan `cekRekaman` untuk semua 36 berkas
- [ ] Tentukan pembagian: sesi 1 boleh dipakai memperbaiki model, sesi 2 hanya untuk ujian akhir. Tulis aturan ini di `docs/protokol-rekaman.md`

### Cara tahu sudah benar

- [ ] 36 berkas dan 36 baris metadata
- [ ] Semua lolos `cekRekaman`
- [ ] Dasbor menampilkan capaian data 36 dari 36

### Yang dikumpulkan

Rekaman dan metadata lewat Pull Request.

## S-07 Betulkan arah sumbu HP

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 15 Feb 2027 sampai **21 Feb 2027** (minggu 7) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | S-06 |
| **Platform** | MATLAB |

### Tujuan

Mencari dan membetulkan perbedaan arah antara HP kita dan HP di dataset. Selesaikan paling lambat Kamis 18 Februari karena ditunggu K-07 dan D-07.

Analogi: dataset ditulis dengan peta yang utaranya di atas, sedangkan HP kita bisa saja memegang peta miring. Matriks R memutar petanya.

### Langkah

- [ ] Bandingkan rata rata tiap sumbu, hanya memakai sesi 1:

```matlab
addpath("src")
train = loadUciHar("UCI HAR Dataset", "train");
meta  = readtable("data/metadata_rekaman.csv", TextType="string");
for a = ["STANDING","SITTING","LAYING"]
    ds = squeeze(mean(train.signals(train.labels == a, :, 7:9), [1 2]))';
    berkas = meta.file(meta.aktivitas == a & meta.sesi == 1);
    hp = zeros(numel(berkas), 3);
    for i = 1:numel(berkas)
        X = preprocessPhoneLog(fullfile("data/rekaman", berkas(i)));
        M = vertcat(X{:});
        hp(i,:) = mean(M(:,4:6));
    end
    fprintf("%-9s dataset %6.2f %6.2f %6.2f | HP %6.2f %6.2f %6.2f\n", a, ds, mean(hp,1))
end
```

- [ ] Kalau sumbunya sudah cocok, R adalah `eye(3)` dan langkah ini selesai
- [ ] Kalau tertukar, susun R. Contoh HP dipasang tegak sehingga gravitasi ada di y, sedangkan dataset di x:

```matlab
R = [0 1 0; -1 0 0; 0 0 1];    % x baru = y lama, y baru = minus x lama
det(R)                          % harus 1, artinya putaran murni
```

- [ ] Jalankan ulang perbandingan dengan `preprocessPhoneLog(berkas, R)`
- [ ] Simpan R ke `models/rotasi.mat` dan tulis cara menemukannya di `docs/protokol-rekaman.md`
- [ ] Buat gambar berdampingan: satu window WALKING dari dataset dan satu dari HP

### Cara tahu sudah benar

- [ ] `det(R)` bernilai 1
- [ ] Pada STANDING, sumbu dengan nilai terbesar sudah sama antara HP dan dataset

### Yang dikumpulkan

`models/rotasi.mat`, gambar pembanding, dan penjelasan.

## S-08 Grafik garis waktu dan video demo

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 22 Feb 2027 sampai **28 Feb 2027** (minggu 8) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | S-07, K-06 |
| **Platform** | MATLAB, perekam layar, HP |

### Tujuan

Bukti yang mudah dipahami orang awam: grafik tebakan sepanjang waktu dan video pendek.

### Langkah

- [ ] Buat `src/plotTimeline.m` paling lambat Rabu 24 Februari, karena dipakai K-08:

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

- [ ] Rekam 3 sesi campuran, satu per orang, mengikuti urutan di target data dan saran gerakan (bab Target pengambilan data dan saran gerakan). Simpan di `data/sample`, misalnya `P1_CAMPURAN_s1.mat`, dan jangan dimasukkan ke metadata
- [ ] Catat detik perpindahan gerakannya di komentar tiket
- [ ] Tampilkan hasilnya dengan `plotTimeline`, simpan gambarnya ke `laporan/gambar/garis-waktu.png`
- [ ] Rekam video demo 1 sampai 2 menit: HP di pinggang, gerakan, lalu grafik hasilnya. Wajah orang lain jangan ikut terekam
- [ ] Unggah video ke YouTube sebagai Unlisted atau ke Google Drive dengan akses tautan, tulis linknya di komentar

### Cara tahu sudah benar

- [ ] Grafik menunjukkan perubahan berdiri, berjalan, berdiri
- [ ] Video bisa dibuka dari mode penyamaran browser

### Yang dikumpulkan

`src/plotTimeline.m`, gambar, dan link video.

# Tiket Maret 2027

Penutup setiap tiket sama seperti bulan Januari.

## K-09 Pemeriksaan akhir dan kirim ke MathWorks

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 1 Mar 2027 sampai **5 Mar 2027** (minggu 9) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-08, D-09, S-09 |
| **Platform** | Browser, email registrasi, GitHub |

### Tujuan

Submission terkirim paling lambat Jumat 5 Maret, sebelum libur panjang Nyepi dan Lebaran.

### Langkah

- [ ] Senin sampai Rabu: tinjau semua Pull Request yang masih terbuka
- [ ] Kamis: rapat 1 jam. Tiap anggota menjelaskan satu berkas buatan anggota lain, karena reviewer bisa meminta penjelasan
- [ ] Pastikan S-09 sudah menyatakan repo aman dan lolos uji salinan bersih
- [ ] Buka repo dari mode penyamaran browser, pastikan README dan gambar tampil
- [ ] Buka halaman proyek 232, klik tautan submission, isi dengan email yang sama seperti saat registrasi
- [ ] Tulis nama lengkap ketiga anggota di formulir, supaya semuanya bisa menerima sertifikat
- [ ] Baca ulang isian, lalu kirim
- [ ] Simpan screenshot halaman konfirmasi, kirim ke dosen sebagai bukti submission
- [ ] Buat penanda versi: halaman utama repo, Releases, Create a new release, beri tag `v1.0`

### Cara tahu sudah benar

- [ ] Halaman atau email konfirmasi submission sudah ada
- [ ] Nama ketiga anggota tercantum

### Yang dikumpulkan

Screenshot konfirmasi sebagai komentar tiket.

## K-10 Pantau review dan tulis Bab 1 serta Bab 3

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 16 Mar 2027 sampai **21 Mar 2027** (minggu 11) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-09 |
| **Platform** | Email, GitHub |

### Tujuan

Pertanyaan reviewer dijawab cepat, dan dua bab laporan selesai. Tidak ada tiket pada 6 sampai 15 Maret karena libur Nyepi dan Lebaran.

### Langkah

- [ ] Selama libur, cukup cek email registrasi dan folder spam dua hari sekali
- [ ] Kalau reviewer meminta revisi, buat tiket baru berlabel `kendala` dan tugaskan ke pemilik bagiannya
- [ ] Kalau sampai 19 Maret belum ada kabar, kirim email sopan untuk menanyakan status
- [ ] Tulis `laporan/01-pendahuluan.md`: latar belakang, tujuan, manfaat, ruang lingkup
- [ ] Tulis bagian model dan integrasi di `laporan/03-metode.md`
- [ ] Ganti semua tanda `[ISI: ...]` pada bagian kamu
- [ ] Kirim perkembangan ke dosen

### Cara tahu sudah benar

- [ ] Tidak ada tanda `[ISI: ...]` tersisa di bagian kamu

### Yang dikumpulkan

Dua berkas bab lewat Pull Request.

## K-11 Gabungkan laporan akhir dan serahkan

| | |
| --- | --- |
| **Penanggung jawab** | Ketua (Sandy) (Ketua, deep learning dan integrasi) |
| **Peninjau hasil** | Anggota 2 |
| **Dikerjakan** | 22 Mar 2027 sampai **28 Mar 2027** (minggu 12) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-10, D-10, S-10, S-11 |
| **Platform** | GitHub Actions, Word atau Google Docs |

### Tujuan

Satu dokumen laporan akhir berisi lima bab dan tiga logbook, siap ditandatangani.

### Langkah

- [ ] Pastikan logbook Maret dari S-11 sudah ada, targetnya Jumat 26 Maret
- [ ] Ikuti panduan laporan akhir (bab Laporan akhir)
- [ ] Jalankan workflow "4. Gabung laporan akhir"
- [ ] Periksa ringkasan workflow: jumlah tanda `[ISI: ...]` harus 0
- [ ] Unduh DOCX, sesuaikan dengan format kampus: sampul, margin, nomor halaman, daftar isi
- [ ] Isi NIM, nama dosen, dan data pribadi hanya di berkas Word, jangan di repo
- [ ] Minta kedua anggota membaca sampai habis dan mencatat koreksi
- [ ] Lampirkan sertifikat MathWorks, atau bukti submission kalau sertifikat belum terbit
- [ ] Kirim ke dosen, minta tanda tangan

### Cara tahu sudah benar

- [ ] Dosen menyatakan laporan diterima, atau revisinya sudah dikerjakan

### Yang dikumpulkan

PDF laporan versi repo, tanpa data pribadi, dan bukti pengiriman ke dosen.

## D-09 Tulis README untuk reviewer

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 1 Mar 2027 sampai **3 Mar 2027** (minggu 9) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-08, D-08 |
| **Platform** | GitHub, MATLAB |

### Tujuan

README berbahasa Inggris yang membuat reviewer paham dan bisa menjalankan proyek dalam 5 menit. Selesai paling lambat Rabu 3 Maret.

### Langkah

- [ ] Salin isi `README.md` yang sekarang ke `docs/README-tim.md`, supaya panduan tim tidak hilang
- [ ] Tulis `README.md` baru dengan judul bagian berikut: Project details, How to run, Demo/Results, Limitations, Reference, AI assistance
- [ ] Baris pertama: `Solution to MATLAB and Simulink Challenge project 232 Human Motion Recognition Using IMUs`, beserta link program dan link proyek
- [ ] How to run: versi MATLAB, daftar toolbox, cara clone, buka `main.mlx`, tekan Run, cara menjalankan `tests/verifyPipeline.m`
- [ ] Results: tabel perbandingan dari D-07, confusion matrix, garis waktu, dan link video dari S-08
- [ ] Limitations: tulis jujur hal yang belum bagus, misalnya kepekaan terhadap arah HP
- [ ] Reference: UCI HAR (Anguita dkk. 2013), contoh MathWorks yang dipakai
- [ ] AI assistance: sebut alat AI yang dipakai dan untuk bagian apa, sesuai kenyataan. Aturannya ada di [Generative AI Guidelines](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/wiki/Generative-AI-Guidelines)
- [ ] Cocokkan setiap angka di README dengan hasil `main.mlx`

### Cara tahu sudah benar

- [ ] Semua gambar tampil di halaman GitHub
- [ ] Orang yang belum pernah melihat proyek ini bisa menjalankannya hanya dari README

### Yang dikumpulkan

`README.md` lewat Pull Request.

## D-10 Tulis Bab 2 dan Bab 4

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 16 Mar 2027 sampai **21 Mar 2027** (minggu 11) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | D-07, K-09 |
| **Platform** | GitHub |

### Tujuan

Bagian teori dan hasil laporan selesai, dengan angka yang bisa dilacak.

### Langkah

- [ ] Tulis `laporan/02-tinjauan-pustaka.md`: IMU, pengenalan aktivitas, ML klasik, 1D CNN, metrik penilaian. Minimal 5 sumber
- [ ] Tulis `laporan/04-hasil.md`: hasil di dataset, hasil di data HP, perbandingan model, analisis kesalahan
- [ ] Sisipkan gambar dari `laporan/gambar`, contoh penulisannya: `![Confusion matrix CNN](gambar/cm-cnn.png)`
- [ ] Setiap gambar diberi nomor dan dijelaskan minimal 2 kalimat
- [ ] Setiap angka dicocokkan dengan berkas CSV di folder `laporan`
- [ ] Pakai kalimat sendiri. Kalau mengutip, tulis sumbernya

### Cara tahu sudah benar

- [ ] Angka di Bab 4 sama dengan angka di README
- [ ] Tidak ada tanda `[ISI: ...]` tersisa

### Yang dikumpulkan

Dua berkas bab lewat Pull Request.

## D-11 Slide presentasi dan latihan

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 2 (Data, ML klasik dan evaluasi) |
| **Peninjau hasil** | Anggota 3 |
| **Dikerjakan** | 22 Mar 2027 sampai **28 Mar 2027** (minggu 12) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | D-10 |
| **Platform** | Google Slides, PowerPoint, atau Canva |

### Tujuan

Presentasi 10 sampai 15 menit yang bisa dibawakan bertiga.

### Langkah

- [ ] Susun maksimal 12 slide: masalah, tujuan, cara kerja, data, model, hasil, data HP, demo, keterbatasan, kesimpulan
- [ ] Satu slide satu pesan. Judul slide ditulis sebagai kalimat kesimpulan
- [ ] Sisipkan video demo dari S-08 dan simpan juga salinan luring
- [ ] Bagi waktu bicara sama rata untuk tiga orang
- [ ] Buat daftar 10 pertanyaan yang mungkin muncul beserta jawabannya
- [ ] Latihan dua kali sambil dihitung waktunya

### Cara tahu sudah benar

- [ ] Latihan kedua selesai dalam 15 menit
- [ ] Setiap anggota bisa menjawab pertanyaan tentang bagian anggota lain

### Yang dikumpulkan

Berkas slide atau link, dan daftar pertanyaan jawaban.

## S-09 Uji salinan bersih dan periksa privasi

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 1 Mar 2027 sampai **4 Mar 2027** (minggu 9) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | K-08, D-09 |
| **Platform** | GitHub Desktop, MATLAB |

### Tujuan

Berperan sebagai reviewer: memastikan repo jalan di tempat baru dan tidak memuat data pribadi. Selesai paling lambat Kamis 4 Maret.

### Langkah

- [ ] Clone repo ke folder baru, misalnya Desktop, jangan memakai folder kerja lama
- [ ] Buka MATLAB, pindah ke folder baru itu, jalankan `main.mlx`
- [ ] Jalankan `tests/verifyPipeline.m`, pastikan muncul LULUS
- [ ] Ulangi di MATLAB Online kalau memungkinkan
- [ ] Setiap error dicatat di komentar dan ditugaskan ke penanggung jawabnya
- [ ] Periksa privasi. Di kotak pencarian GitHub, cari dalam repo ini: NIM, nomor HP, alamat, email pribadi
- [ ] Periksa semua gambar di tiket, logbook, dan folder repo. Repo ini publik, jadi tiket, komentar, dan riwayat lama bisa dibaca siapa pun
- [ ] Pastikan rekaman tidak memuat variabel `Position`:

```matlab
f = dir("data/**/*.mat");
for i = 1:numel(f)
    isi = who("-file", fullfile(f(i).folder, f(i).name));
    if any(isi == "Position"), disp("Hapus Position dari " + f(i).name), end
end
```

- [ ] Periksa ukuran berkas, tidak ada yang di atas 50 MB
- [ ] Tulis kesimpulan di komentar K-09: aman atau belum

### Cara tahu sudah benar

- [ ] `main.mlx` dan tes berjalan di folder baru tanpa mengubah kode
- [ ] Tidak ada data pribadi yang tersisa

### Yang dikumpulkan

Daftar hasil pemeriksaan sebagai komentar tiket.

## S-10 Tulis bagian data dan hardware serta Bab 5

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 16 Mar 2027 sampai **21 Mar 2027** (minggu 11) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | S-07, K-09 |
| **Platform** | GitHub |

### Tujuan

Pembaca bisa mengulang cara kita merekam data, dan laporan punya kesimpulan yang jujur.

### Langkah

- [ ] Tulis bagian sensor, protokol rekaman, dan prapemrosesan di `laporan/03-metode.md`. Sepakati dengan ketua supaya tidak mengubah bagian yang sama
- [ ] Sertakan foto posisi HP dan tabel 36 rekaman
- [ ] Jelaskan perbaikan arah sumbu dan matriks R dengan bahasa sederhana
- [ ] Tulis `laporan/05-penutup.md`: kesimpulan yang menjawab setiap tujuan di Bab 1, lalu saran pengembangan
- [ ] Kalau tiket opsional S-11X dikerjakan, tulis hasilnya sebagai subbab tersendiri

### Cara tahu sudah benar

- [ ] Jumlah tujuan di Bab 1 sama dengan jumlah jawaban di Bab 5
- [ ] Tidak ada tanda `[ISI: ...]` tersisa

### Yang dikumpulkan

Dua berkas bab lewat Pull Request.

## S-11 Logbook Maret dan lampiran

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 22 Mar 2027 sampai **26 Mar 2027** (minggu 12) |
| **Perkiraan waktu** | 8 jam |
| **Harus selesai dulu** | S-10 |
| **Platform** | GitHub Actions |

### Tujuan

Logbook Maret selesai dan semua bukti tersimpan rapi. Selesai paling lambat Jumat 26 Maret karena dipakai K-11.

### Langkah

- [ ] Ingatkan semua anggota melengkapi catatan harian paling lambat 25 Maret
- [ ] Pimpin rapat evaluasi, isi `logbook/evaluasi/2027-03.md`
- [ ] Jalankan workflow "3. Susun logbook bulanan" untuk 2027-03
- [ ] Baca ketiga logbook berurutan. Pastikan total jam masuk akal dan tidak ada tanggal kembar
- [ ] Kalau masih ada kegiatan setelah 26 Maret, minta ketua menjalankan ulang workflow di hari terakhir
- [ ] Susun `laporan/06-lampiran.md`: link repo, link video, daftar berkas, bukti submission
- [ ] Simpan cadangan repo: halaman utama, Code, Download ZIP, taruh di Google Drive tim

### Cara tahu sudah benar

- [ ] Tiga PDF logbook ada di folder `logbook`
- [ ] Semua link di lampiran bisa dibuka

### Yang dikumpulkan

Logbook Maret, lampiran, dan cadangan repo.

# Tiket opsional

## S-11X Opsional: sensor Arduino dan MPU6050

| | |
| --- | --- |
| **Penanggung jawab** | Anggota 3 (Sensor HP, pengujian lapangan dan hardware) |
| **Peninjau hasil** | Ketua (Sandy) |
| **Dikerjakan** | 15 Feb 2027 sampai **21 Mar 2027** (minggu 8) |
| **Perkiraan waktu** | 12 jam |
| **Harus selesai dulu** | S-06 |
| **Platform** | Arduino Uno, modul MPU6050, 4 kabel jumper, MATLAB Support Package for Arduino Hardware |

### Tujuan

Menunjukkan bahwa model yang sama bisa menerima data dari sensor di luar HP. Kerjakan hanya kalau semua tiket wajib milikmu sudah selesai tepat waktu. Tiket ini tidak memengaruhi persentase progres.

### Langkah

- [ ] Pastikan syarat di panduan hardware (bab Hardware) terpenuhi, dan ketua setuju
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

### Cara tahu sudah benar

- [ ] Rekaman Arduino lolos `preprocessPhoneLog`
- [ ] Model memberi tebakan untuk rekaman itu

### Yang dikumpulkan

Kode, satu rekaman contoh, foto rangkaian, dan ringkasan setengah halaman.

# Daftar sumber belajar

Semua bahan di bawah gratis diakses, kecuali yang diberi catatan. Urutannya mengikuti urutan pengerjaan.

## Halaman resmi proyek

| Resource | Dipakai untuk |
| --- | --- |
| [Deskripsi proyek 232](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/tree/main/projects/Human%20Motion%20Recognition%20Using%20IMUs) | Requirement yang dinilai reviewer |
| [Form register](https://www.mathworks.com/academia/student-challenge/mathworks-excellence-in-innovation-signup.html?tfa_1=Human%20Motion%20Recognition%20Using%20IMUs&tfa_2=232) | Mendaftarkan niat mengerjakan |
| [Form submission](https://www.mathworks.com/academia/student-challenge/mathworks-excellence-in-innovation-submission-form.html?tfa_1=Human%20Motion%20Recognition%20Using%20IMUs&tfa_2=232) | Mengirim link repo untuk direview |
| [Wiki program](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/wiki) | Alur, tenggat 4 bulan, daftar reward |
| [Submission dan Repository Guidelines](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/wiki/Submission-Instructions-&-Project-Repository-Guidelines) | Checklist struktur repo |
| [Generative AI Guidelines](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/wiki/Generative-AI-Guidelines) | Aturan pemakaian AI |
| [Template repo ProjectSolution](https://github.com/robertogl/ProjectSolution) | Titik awal repo dan judul bagian README |
| [Forum diskusi proyek](https://github.com/mathworks/MathWorks-Excellence-in-Innovation/discussions/66) | Bertanya ke engineer MathWorks |

## Kursus interaktif gratis (Onramp)

Menurut FAQ MathWorks, semua kursus Onramp gratis untuk siapa pun yang punya akun MathWorks; kursus lain di luar Onramp butuh langganan. Semua bisa dibuka dari [MATLAB Academy](https://matlabacademy.mathworks.com/).

| Kursus | Kapan | Catatan |
| --- | --- | --- |
| MATLAB Onramp | Minggu 1 | Dasar sintaks, array, plot |
| Machine Learning Onramp | Minggu 4 | Klasifikasi, sejalan dengan Langkah 6 |
| [Signal Processing Onramp](https://matlabacademy.mathworks.com/details/signal-processing-onramp/signalprocessing) | Kapan saja, tambahan | Spektrum dan filter, berguna untuk fitur dan pemisahan gravitasi |
| [Deep Learning Onramp](https://matlabacademy.mathworks.com/details/deep-learning-onramp/deeplearning) | Minggu 5 | Contohnya klasifikasi gambar; konsep training tetap terpakai |

[FAQ kursus online MathWorks](https://www.mathworks.com/learn/training/online-courses-faq.html)

## Dokumentasi dan contoh MATLAB

| Resource | Dipakai untuk |
| --- | --- |
| [Human Activity Learning](https://www.mathworks.com/matlabcentral/mlc-downloads/downloads/submissions/50232/versions/9/previews/MachineLearningMadeEasy_FEX/HumanActivity/html/Human_Activity_Learning.html) | Contoh awal yang disebut di deskripsi proyek |
| [Human Activity Recognition Using Signal Feature Extraction and Machine Learning](https://www.mathworks.com/help/signal/ug/human-activity-recognition-using-signal-feature-extraction-and-machine-learning.html) | Ekstraksi fitur waktu dan frekuensi lalu SVM, dari sinyal accelerometer HP |
| [Human Activity Recognition Simulink Model for Smartphone Deployment](https://www.mathworks.com/help/stats/human-activity-recognition-simulink-model-for-deployment.html) | Alur Classification Learner sampai model di HP, bahan nilai tambah |
| [Sequence Classification Using 1-D Convolutions](https://www.mathworks.com/help/deeplearning/ug/sequence-classification-using-1-d-convolutions.html) | Dasar arsitektur 1D CNN di Langkah 8 |
| [Sequence Classification Using Deep Learning](https://www.mathworks.com/help/nnet/examples/classify-sequence-data-using-lstm-networks.html) | Dasar BiLSTM di Langkah 8 |
| [Sequence-to-Sequence Classification Using 1-D Convolutions](https://www.mathworks.com/help/deeplearning/ug/sequence-to-sequence-classification-using-1-d-convolutions.html) | Contoh aktivitas dari accelerometer HP dengan label per waktu, bahan lanjutan |
| [Sensor Data Collection with MATLAB Mobile](https://www.mathworks.com/help/matlabmobile/ug/sensor-data-collection-with-matlab-mobile.html) | Pengaturan sensor, log, unggah ke MATLAB Drive, arah sumbu |
| [Stream Sensor Data with MATLAB Object Properties](https://www.mathworks.com/help/matlabmobile/ug/stream-sensor-data-with-mobiledev-logging-property.html) | Objek mobiledev, satuan, sample rate, bahan demo real time |
| [readMobileSensorData](https://www.mathworks.com/help/matlab/ref/readmobilesensordata.html) | Membaca log yang dipindah manual lewat kabel |
| [Use Git in MATLAB](https://ch.mathworks.com/help/matlab/matlab_prog/use-git-in-matlab.html) | Clone, commit, push dari dalam MATLAB |
| [Set Up Git Source Control](https://ch.mathworks.com/help/simulink/ug/set-up-git-source-control.html) | Mendaftarkan file .mlx dan .mat sebagai biner |
| [System requirements MATLAB untuk Mac, R2025b](https://www.mathworks.com/content/dam/mathworks/mathworks-dot-com/support/sysreq/files/system-requirements-release-2025b-macintosh.pdf) | RAM, ruang penyimpanan, catatan GPU |

## Dataset

| Dataset | Isi | Kapan dipakai |
| --- | --- | --- |
| [UCI HAR](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones) | 30 orang, HP di pinggang, 6 aktivitas, 50 Hz, 10.299 window, 58,2 MB | Dataset utama |
| [UCI HAR versi baru dengan transisi postur](https://archive.ics.uci.edu/dataset/341/smartphone+based+recognition+of+human+activities+and+postural+transitions) | Sinyal mentah utuh tanpa dipotong window, plus label transisi | Kalau ingin meniru persis proses windowing sendiri |
| [HARTH](https://archive.ics.uci.edu/dataset/779/harth) | 22 orang, dua accelerometer di paha dan punggung bawah, 50 Hz, 12 aktivitas, tanpa gyroscope | Pembanding atau variasi multi sensor |

## Paper rujukan

| Paper | Kenapa dibaca |
| --- | --- |
| [Anguita dkk. 2013, A Public Domain Dataset for Human Activity Recognition using Smartphones](https://www.semanticscholar.org/paper/A-Public-Domain-Dataset-for-Human-Activity-using-Anguita-Ghio/83de43bc849ad3d9579ccf540e6fe566ef90a58e) | Paper dataset UCI HAR, wajib disitasi |
| [Logacjov dkk. 2021, HARTH](https://doi.org/10.3390/s21237853) | Membandingkan SVM, KNN, random forest, CNN, dan BiLSTM untuk HAR; SVM terbaik dengan F1 0,81 |
| [Bai dkk. 2018, perbandingan jaringan konvolusi dan rekuren untuk urutan](https://arxiv.org/abs/1803.01271) | Dasar argumen CNN bisa menyamai RNN, dirujuk contoh MathWorks |

## Submission yang sudah diterima, untuk dipelajari

| Repo | Pendekatan | Yang bisa ditiru |
| --- | --- | --- |
| [EdgeHAR](https://github.com/bcap52/EdgeHAR-Efficient-Human-Activity-Recognition-Using-IMU-Sensors) (Juli 2026) | HARTH, window 2,5 detik, fitur mean dan simpangan baku, regresi logistik, akurasi tes sekitar 93,2% | main_script.mlx sekali jalan, rekaman MATLAB Mobile di repo, bagian keterbatasan yang jujur |
| [ActivityRecognition 1DCNN](https://github.com/BHOGALA-SRIKA/ActivityRecognition-1DCNN) (Juli 2026) | UCI HAR 9 kanal, 1D CNN, 91,92% | Tes verify_pipeline dengan PASS atau FAIL, laporan PDF di docs, catatan bantuan AI |
| [Human running Recognition](https://github.com/StavrosKeda/Human-running-Recognition-Using-AI) (Februari 2024) | Data MATLAB Mobile sendiri, spektrogram, GoogLeNet, lari atau tidak | Deteksi langsung dari HP dan video demo |

Posisi rancangan ini: menggabungkan dataset publik, perbandingan ML klasik dan deep learning, serta uji data HP sendiri dalam satu repo, sehingga mencakup kekuatan dari ketiga contoh di atas.
