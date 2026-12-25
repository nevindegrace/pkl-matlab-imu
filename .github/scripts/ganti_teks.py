"""Sekali pakai: daftar penggantian kode tiket dan sebutan anggota."""
import re
NAMA = {"K": "Sandy", "D": "Keiza", "S": "Bimo"}
PASTI = [
    ("| Minggu | Tanggal | Ketua (K) | Anggota 2 (D) | Anggota 3 (S) |", "| Minggu | Tanggal | Sandy (ketua) | Keiza | Bimo |"),
    ("| 1, ketua | Koordinasi, deep learning, integrasi, submission | K-01 sampai K-11 |",
     "| Sandy, ketua | Fleksibel di hardware, sensor, dan data. Memegang koordinasi, model, integrasi, submission | Sandy-01 sampai Sandy-11 |"),
    ("| 2 | Dataset, ML klasik, evaluasi, README | D-01 sampai D-11 |\n| 3 | Sensor HP, rekaman, pengujian, hardware | S-01 sampai S-11 |",
     "| Bimo | Hardware dan sensor: sensor HP, rekaman, pengujian | Bimo-01 sampai Bimo-11 |\n| Keiza | Data: dataset, ML klasik, evaluasi, README | Keiza-01 sampai Keiza-11 |"),
    ("Anggota 2 memeriksa ketua, Anggota 3 memeriksa Anggota 2, dan ketua memeriksa Anggota 3",
     "Keiza memeriksa Sandy, Bimo memeriksa Keiza, dan Sandy memeriksa Bimo"),
    ("artinya Anggota 1, berjalan, sesi 1", "artinya peserta P1, berjalan, sesi 1"),
    ("isi nama dan username kedua anggota", "isi username GitHub Bimo dan Keiza"),
    ("Yang diperbarui hanya nama dan penugasannya", "Yang diperbarui hanya nama, peran, dan penugasannya"),
    ("[ISI: Ketua.", "[ISI: Sandy."), ("| Ketua |", "| Sandy |"), ("| Ketua (K-04)", "| Sandy (K-04)"),
    ("| Ketua sebagai peninjau", "| Sandy sebagai peninjau"),
]


def ubah(teks):
    for a, b in PASTI:
        teks = teks.replace(a, b)
    teks = teks.replace("Anggota 2", "Keiza").replace("Anggota 3", "Bimo")
    return re.sub(r"\b([KDS])-(\d\dX?)\b", lambda m: f"{NAMA[m[1]]}-{m[2]}", teks)
