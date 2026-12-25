---
kode: Sandy-02
judul: Latihan Pull Request dan jalankan contoh resmi 1D CNN
pic: 1
minggu: 2
mulai: 2027-01-11
target: 2027-01-17
jam: 8
butuh: Sandy-01
platform: MATLAB, Deep Learning Toolbox, GitHub Desktop
---

## Tujuan

Seluruh anggota pernah mengirim satu Pull Request, dan ketua sudah melihat 1D CNN bekerja pada contoh resmi sebelum memakainya di data sendiri.

## Langkah

- [ ] Selesaikan MATLAB Onramp kalau belum pernah
- [ ] Baca [cara kerja di GitHub](docs/03-cara-kerja-github.md), lalu praktikkan: buat branch, ubah satu baris di `docs/tim.md`, kirim Pull Request
- [ ] Dampingi kedua anggota sampai masing masing berhasil mengirim satu Pull Request latihan
- [ ] Di MATLAB, jalankan perintah ini untuk membuka contoh resmi:

```matlab
web("https://www.mathworks.com/help/deeplearning/ug/sequence-classification-using-1-d-convolutions.html")
```

- [ ] Klik Open Live Script atau salin perintah `openExample` dari halaman itu, lalu jalankan per bagian tanpa mengubah kodenya
- [ ] Catat bentuk data yang dipakai contoh itu: ukuran satu sel data, tipe label, dan fungsi training
- [ ] Tulis dengan kalimat sendiri apa tugas setiap layer, simpan di `docs/catatan-cnn.md`

## Cara tahu sudah benar

- [ ] Contoh resmi selesai training dan menampilkan akurasi
- [ ] Ada tiga Pull Request latihan yang sudah digabung, satu dari tiap anggota

## Yang dikumpulkan

`docs/catatan-cnn.md` lewat Pull Request.
