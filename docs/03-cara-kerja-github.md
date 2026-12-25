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
