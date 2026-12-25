---
kode: Bimo-09
judul: Uji salinan bersih dan periksa privasi
pic: 2
minggu: 9
mulai: 2027-03-01
target: 2027-03-04
jam: 8
butuh: Sandy-08, Keiza-09
platform: GitHub Desktop, MATLAB
---

## Tujuan

Berperan sebagai reviewer: memastikan repo jalan di tempat baru dan tidak memuat data pribadi. Selesai paling lambat Kamis 4 Maret.

## Langkah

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
- [ ] Tulis kesimpulan di komentar [[Sandy-09]]: aman atau belum

## Cara tahu sudah benar

- [ ] `main.mlx` dan tes berjalan di folder baru tanpa mengubah kode
- [ ] Tidak ada data pribadi yang tersisa

## Yang dikumpulkan

Daftar hasil pemeriksaan sebagai komentar tiket.
