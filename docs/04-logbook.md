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
| Januari | Sandy (Sandy-04) | 30 Januari | 31 Januari |
| Februari | Keiza (Keiza-08) | 27 Februari | 28 Februari |
| Maret | Bimo (Bimo-11) | 25 Maret | 26 Maret |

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
