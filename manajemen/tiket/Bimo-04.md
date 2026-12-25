---
kode: Bimo-04
judul: Rekam data gelombang 1 dari tiga orang
pic: 2
minggu: 4
mulai: 2027-01-25
target: 2027-01-31
jam: 8
butuh: Bimo-02, Bimo-03
platform: MATLAB Mobile, strap pinggang, MATLAB Drive
---

## Tujuan

18 rekaman: 3 orang x 6 aktivitas x 1 sesi. Semua anggota ikut direkam, supaya data berasal dari orang yang berbeda.

## Langkah

- [ ] Baca cara melakukan tiap gerakan di [target data dan saran gerakan](docs/08-pengambilan-data.md)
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

## Cara tahu sudah benar

- [ ] Ada 18 berkas dan 18 baris metadata
- [ ] Semua berkas lolos `preprocessPhoneLog` tanpa error
- [ ] Setelah Pull Request digabung, dasbor menampilkan capaian data 18 dari 36

## Yang dikumpulkan

Berkas rekaman dan metadata lewat Pull Request.
