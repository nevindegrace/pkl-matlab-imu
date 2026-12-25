---
kode: Bimo-06
judul: Rekam data gelombang 2
pic: 2
minggu: 6
mulai: 2027-02-08
target: 2027-02-14
jam: 8
butuh: Bimo-05
platform: MATLAB Mobile, strap pinggang, MATLAB
---

## Tujuan

18 rekaman tambahan di hari berbeda, sehingga total 36. Hari berbeda membuat datanya lebih mirip pemakaian nyata.

## Langkah

- [ ] Baca hasil pemeriksaan [[Bimo-05]], tulis dua hal yang diperbaiki dari gelombang 1
- [ ] Jadwalkan rekaman. Bulan puasa diperkirakan mulai pekan ini, jadi pilih waktu yang nyaman bagi semua
- [ ] Rekam ulang 6 aktivitas untuk 3 orang, beri nama sesi `s2`
- [ ] Pakai tempat berbeda kalau bisa, misalnya lantai lain atau tangga lain, dan tulis di kolom catatan
- [ ] Tambahkan 18 baris ke metadata
- [ ] Jalankan `cekRekaman` untuk semua 36 berkas
- [ ] Tentukan pembagian: sesi 1 boleh dipakai memperbaiki model, sesi 2 hanya untuk ujian akhir. Tulis aturan ini di `docs/protokol-rekaman.md`

## Cara tahu sudah benar

- [ ] 36 berkas dan 36 baris metadata
- [ ] Semua lolos `cekRekaman`
- [ ] Dasbor menampilkan capaian data 36 dari 36

## Yang dikumpulkan

Rekaman dan metadata lewat Pull Request.
