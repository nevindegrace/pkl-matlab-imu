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
3. Klik **Run workflow**, isi username GitHub Bimo dan Keiza, klik tombol hijau **Run workflow**.
4. Tunggu sekitar 2 menit sampai muncul centang hijau.
5. Buka tab **Issues**. Ada 34 tiket (33 wajib dan 1 opsional) dan satu dasbor progres.

Kalau undangan baru diterima setelah langkah ini, jalankan workflow yang sama sekali lagi. Tiket tidak akan dobel dan centang yang sudah ada tidak hilang. Yang diperbarui hanya nama, peran, dan penugasannya.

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
