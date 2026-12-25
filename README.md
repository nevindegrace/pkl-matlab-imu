# PKL: Human Motion Recognition Using IMUs

Komputer menebak aktivitas seseorang (berjalan, naik tangga, turun tangga, duduk, berdiri, berbaring) dari sensor gerak di HP. Proyek ini adalah solusi untuk [MATLAB and Simulink Challenge Project nomor 232](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/tree/main/projects/Human%20Motion%20Recognition%20Using%20IMUs).

Pelaksanaan: 4 Januari sampai 31 Maret 2027, tiga anggota. Repo ini publik, jadi jangan menulis NIM, nomor HP, atau alamat di mana pun.

## Mau apa hari ini?

| Kebutuhan | Buka |
| --- | --- |
| Melihat persentase progres | [Issues](../../issues), lalu klik **Dasbor progres PKL** yang tersemat di atas |
| Mengerjakan tugasku | [Tiket yang ditugaskan kepadaku](../../issues?q=is%3Aopen+label%3Atiket+assignee%3A%40me) |
| Mengisi logbook | [Isi catatan harian](../../issues/new?template=logbook.yml) |
| Baru pertama kali | [Mulai dari nol](docs/02-mulai-dari-nol.md) |
| Lupa cara kirim pekerjaan | [Cara kerja di GitHub](docs/03-cara-kerja-github.md) |

## Alur proyek

```
Gerakan → sensor HP → potongan 2,56 detik → model → tebakan aktivitas
```

## Pembagian peran

| Anggota | Peran | Tiket |
| --- | --- | --- |
| Sandy, ketua | Fleksibel di hardware, sensor, dan data. Memegang koordinasi, model, integrasi, submission | Sandy-01 sampai Sandy-11 |
| Bimo | Hardware dan sensor: sensor HP, rekaman, pengujian | Bimo-01 sampai Bimo-11 |
| Keiza | Data: dataset, ML klasik, evaluasi, README | Keiza-01 sampai Keiza-11 |

Setiap orang mendapat 11 tiket dengan perkiraan 88 jam.

## Isi folder

| Folder | Isi |
| --- | --- |
| `docs` | Panduan tim |
| `src` | Kode MATLAB |
| `data/rekaman` | Rekaman HP anggota |
| `data/sample` | Sampel kecil untuk demo |
| `models` | Model yang sudah dilatih |
| `tests` | Tes otomatis |
| `logbook` | Logbook bulanan dan evaluasi |
| `laporan` | Bab laporan akhir |
| `manajemen` | Data tim dan sumber isi tiket |

## Panduan

1. [Persiapan ketua](docs/01-persiapan-ketua.md)
2. [Mulai dari nol](docs/02-mulai-dari-nol.md)
3. [Cara kerja di GitHub](docs/03-cara-kerja-github.md)
4. [Logbook](docs/04-logbook.md)
5. [Laporan akhir](docs/05-laporan-akhir.md)
6. [Panduan teknis](docs/06-panduan-teknis.md)
7. [Hardware](docs/07-hardware.md)
8. [Target data dan saran gerakan](docs/08-pengambilan-data.md)
9. [Semua panduan dalam satu berkas](docs/PANDUAN-LENGKAP-PKL.md), tersedia juga sebagai [PDF](docs/PANDUAN-LENGKAP-PKL.pdf)

Lisensi kode: MIT. Dataset: UCI HAR, Anguita dkk. 2013.
