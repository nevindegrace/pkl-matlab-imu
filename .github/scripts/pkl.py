#!/usr/bin/env python3
"""Alat bantu PKL: membuat tiket, menghitung progres, menyusun logbook dan laporan.

Dijalankan otomatis oleh GitHub Actions. Hanya memakai pustaka bawaan Python.
  python pkl.py siapkan | progres | cek-logbook NOMOR | logbook 2027-01 | laporan
"""
import csv
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

AKAR = Path(os.environ.get("AKAR_REPO", Path(__file__).resolve().parents[2]))
API = os.environ.get("GITHUB_API_URL", "https://api.github.com")
REPO = os.environ.get("GITHUB_REPOSITORY", "")
WEB = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
JEDA = float(os.environ.get("JEDA", "1"))
WIB = dt.timezone(dt.timedelta(hours=7))

BULAN = {
    "2027-01": ("Bulan 1: Januari 2027, fondasi dan baseline", "2027-01-31"),
    "2027-02": ("Bulan 2: Februari 2027, model dan data HP", "2027-02-28"),
    "2027-03": ("Bulan 3: Maret 2027, submission dan laporan", "2027-03-31"),
}
NAMA_BULAN = {"2027-01": "Januari 2027", "2027-02": "Februari 2027", "2027-03": "Maret 2027"}
LABEL = {
    "tiket": ("1D76DB", "Tiket kerja PKL"),
    "logbook": ("0E8A16", "Catatan harian logbook"),
    "dasbor": ("5319E7", "Dasbor progres otomatis"),
    "kendala": ("D93F0B", "Ada yang mentok dan butuh bantuan"),
    "opsional": ("C5DEF5", "Tidak dihitung dalam progres"),
    "ketua": ("FBCA04", "Tiket Sandy"),
    "data": ("BFD4F2", "Tiket Keiza"),
    "sensor": ("F9D0C4", "Tiket Bimo"),
}
LABEL_ORANG = {"1": "ketua", "2": "sensor", "3": "data"}
JUDUL_DASBOR = "Dasbor progres PKL (diperbarui otomatis)"


# ---------- Akses GitHub ----------
def api(metode, jalur, data=None, boleh=()):
    url = jalur if jalur.startswith("http") else f"{API}/repos/{REPO}{jalur}"
    for coba in range(4):
        req = urllib.request.Request(
            url, method=metode,
            data=json.dumps(data).encode() if data is not None else None,
            headers={"Authorization": f"Bearer {TOKEN}",
                     "Accept": "application/vnd.github+json",
                     "Content-Type": "application/json",
                     "User-Agent": "alat-pkl"})
        try:
            with urllib.request.urlopen(req) as r:
                isi = r.read()
                return json.loads(isi) if isi else {}
        except urllib.error.HTTPError as e:
            pesan = e.read().decode(errors="replace")
            if e.code in boleh:
                return None
            if e.code in (429, 502, 503) or (e.code == 403 and "rate limit" in pesan.lower()):
                time.sleep(min(60, int(e.headers.get("Retry-After") or 15 * (coba + 1))))
                continue
            raise SystemExit(f"GitHub menolak {metode} {url}: {e.code} {pesan[:400]}")
    raise SystemExit("GitHub sedang membatasi permintaan. Jalankan ulang beberapa menit lagi.")


def semua(jalur):
    hasil, hal = [], 1
    while True:
        sambung = "&" if "?" in jalur else "?"
        bagian = api("GET", f"{jalur}{sambung}per_page=100&page={hal}")
        hasil += bagian
        if len(bagian) < 100:
            return hasil
        hal += 1


def baca_tim():
    return json.loads((AKAR / "manajemen/tim.json").read_text(encoding="utf-8"))


# ---------- Tiket ----------
def baca_tiket():
    daftar = []
    for f in sorted((AKAR / "manajemen/tiket").glob("*.md")):
        _, kepala, isi = f.read_text(encoding="utf-8").split("---\n", 2)
        t = dict(b.split(": ", 1) for b in kepala.strip().splitlines())
        t["butuh"] = [x.strip() for x in t.get("butuh", "").split(",") if x.strip() and x.strip() != "tidak ada"]
        t["isi"] = isi.strip()
        t["bulan"] = t["target"][:7]
        t["opsional"] = t.get("opsional", "tidak") == "ya"
        daftar.append(t)
    return sorted(daftar, key=lambda t: (t["opsional"], t["mulai"], t["pic"]))


def tanggal(iso):
    nama = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {nama[d.month - 1]} {d.year}"


def peninjau(pic):
    return {"1": "3", "2": "1", "3": "2"}[pic]


def badan_tiket(t, tim, nomor=None):
    nomor = nomor or {}
    ref = lambda k: f"#{nomor[k]} ({k})" if k in nomor else k
    syarat = ", ".join(ref(k) for k in t["butuh"]) or "tidak ada, bisa langsung dikerjakan"
    pic, tin = tim[t["pic"]], tim[peninjau(t["pic"])]
    sendiri = nomor.get(t["kode"], "NOMOR_TIKET")
    isi = re.sub(r"\[\[([A-Za-z]+-\w+)\]\]", lambda m: ref(m.group(1)), t["isi"])
    isi = isi.replace("](docs/", f"]({WEB}/{REPO}/blob/main/docs/")
    return f"""<!-- kode:{t['kode']} -->
| | |
| --- | --- |
| **Penanggung jawab** | {pic['nama']} ({pic['peran']}) |
| **Peninjau hasil** | {tin['nama']} |
| **Dikerjakan** | {tanggal(t['mulai'])} sampai **{tanggal(t['target'])}** (minggu {t['minggu']}) |
| **Perkiraan waktu** | {t['jam']} jam |
| **Harus selesai dulu** | {syarat} |
| **Platform** | {t['platform']} |

{isi}

## Penutup tiket

- [ ] Hasil sudah masuk GitHub lewat Pull Request yang memuat tulisan `Closes #{sendiri}`, atau bukti sudah diunggah di komentar tiket ini
- [ ] {tin['nama']} sudah mencoba hasilnya dan menyetujui
- [ ] Catatan harian logbook sudah diisi lewat menu Issues, New issue, Catatan harian logbook

> Mentok lebih dari 1 jam? Tulis komentar di tiket ini: apa yang dicoba, pesan errornya, dan screenshot. Lalu tambahkan label `kendala`.
"""


def siapkan():
    tim = baca_tim()
    if not tim["1"]["github"]:   # ketua = pemilik repo
        tim["1"]["github"] = os.environ.get("GITHUB_REPOSITORY_OWNER", "")
    for i in ("2", "3"):
        for kunci in ("nama", "github"):
            nilai = os.environ.get(f"{kunci.upper()}_{i}", "").strip().lstrip("@")
            if nilai:
                tim[i][kunci] = nilai
    (AKAR / "manajemen/tim.json").write_text(
        json.dumps(tim, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    ada = {l["name"] for l in semua("/labels")}
    for nama, (warna, ket) in LABEL.items():
        if nama not in ada:
            api("POST", "/labels", {"name": nama, "color": warna, "description": ket})

    tonggak = {m["title"]: m["number"] for m in semua("/milestones?state=all")}
    for judul, batas in BULAN.values():
        if judul not in tonggak:
            tonggak[judul] = api("POST", "/milestones", {
                "title": judul, "due_on": f"{batas}T12:00:00Z"})["number"]

    boleh = {i: bool(o["github"]) and api("GET", f"/assignees/{o['github']}", boleh=(404,)) is not None
             for i, o in tim.items()}
    lama = {}
    for s in semua("/issues?state=all"):
        k = re.search(r"<!-- kode:(\S+) -->", s.get("body") or "")
        if k and "pull_request" not in s:
            lama[k.group(1)] = s
    tiket = baca_tiket()
    nomor = {k: s["number"] for k, s in lama.items()}
    baru = 0
    for t in tiket:
        if t["kode"] in nomor:
            continue
        s = api("POST", "/issues", {
            "title": f"[{t['kode']}] {t['judul']}",
            "body": badan_tiket(t, tim),
            "labels": ["tiket", LABEL_ORANG[t["pic"]]] + (["opsional"] if t["opsional"] else []),
            "milestone": tonggak[BULAN[t["bulan"]][0]]})
        nomor[t["kode"]] = s["number"]
        baru += 1
        time.sleep(JEDA)
    for t in tiket:
        ubah = {}
        if t["kode"] not in lama:   # isi tiket lama tidak disentuh supaya centangnya aman
            ubah["body"] = badan_tiket(t, tim, nomor)
        else:
            isi = ganti_kepala(lama[t["kode"]]["body"], badan_tiket(t, tim, nomor))
            if isi != lama[t["kode"]]["body"]:
                ubah["body"] = isi
        punya = lama.get(t["kode"], {}).get("assignees")
        if boleh[t["pic"]] and not punya:
            ubah["assignees"] = [tim[t["pic"]]["github"]]
        if ubah:
            api("PATCH", f"/issues/{nomor[t['kode']]}", ubah)
            time.sleep(JEDA)
    belum = [o["nama"] for i, o in tim.items() if not boleh[i]]
    ringkas(f"Tiket baru dibuat: {baru}. Total tiket: {len(tiket)}.")
    if belum:
        ringkas("Belum bisa ditugaskan otomatis: " + ", ".join(belum) +
                ". Pastikan undangan kolaborator sudah diterima, lalu jalankan workflow ini sekali lagi.")
    progres()


def ganti_kepala(lama, baru):
    """Perbarui nama di tabel kepala dan penutup tanpa menghapus centang."""
    lama = lama.replace("\r\n", "\n")
    tabel = lambda b: re.search(r"\| \| \|\n(?:\|.*\n)+", b)
    a, b = tabel(lama), tabel(baru)
    if a and b:
        lama = lama[:a.start()] + b.group(0) + lama[a.end():]
    tinjau = re.search(r"\] (.+ sudah mencoba hasilnya dan menyetujui)", baru)
    return re.sub(r"\] .+ sudah mencoba hasilnya dan menyetujui", lambda m: "] " + tinjau.group(1), lama)


# ---------- Capaian data ----------
GERAKAN = {"WALKING": "Berjalan", "WALKING_UPSTAIRS": "Naik tangga", "WALKING_DOWNSTAIRS": "Turun tangga",
           "SITTING": "Duduk", "STANDING": "Berdiri", "LAYING": "Berbaring"}
ORANG, SESI = ("P1", "P2", "P3"), ("1", "2")


def capaian_data():
    """Tabel rekaman yang tercatat di metadata dan berkasnya benar ada."""
    f = AKAR / "data/metadata_rekaman.csv"
    ada, hilang = set(), []
    if f.exists():
        teks = f.read_text(encoding="utf-8-sig")
        pemisah = ";" if teks.split("\n", 1)[0].count(";") > teks.split("\n", 1)[0].count(",") else ","
        for r in csv.DictReader(teks.splitlines(), delimiter=pemisah):
            r = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if isinstance(v, str)}
            kunci = (r.get("orang", "").upper(), r.get("aktivitas", "").upper(), r.get("sesi", ""))
            if not r.get("file"):
                continue
            if not (AKAR / "data/rekaman" / r["file"]).is_file():
                hilang.append(r["file"])
            elif kunci[0] in ORANG and kunci[1] in GERAKAN and kunci[2] in SESI:
                ada.add(kunci)
    total = len(ORANG) * len(GERAKAN) * len(SESI)
    b = [f"Rekaman tercatat: {len(ada)} dari {total}. `{balok(100 * len(ada) / total)}`", "",
         "| Gerakan | " + " | ".join(ORANG) + " | Jumlah |", "| --- |" + " --- |" * (len(ORANG) + 1)]
    for g, nama in GERAKAN.items():
        per = [sum((o, g, s) in ada for s in SESI) for o in ORANG]
        b.append(f"| {nama} | " + " | ".join(f"{x} dari {len(SESI)}" for x in per) +
                 f" | {sum(per)} dari {len(ORANG) * len(SESI)} |")
    if hilang:
        b += ["", "Tercatat di metadata tetapi berkasnya tidak ada di `data/rekaman`: " + ", ".join(hilang[:10])]
    return b


# ---------- Progres ----------
def persen(s):
    """Tertutup = 100%. Terbuka = porsi langkah tercentang, maksimal 90% sampai ditutup."""
    if s["state"] == "closed":
        return 0.0 if s.get("state_reason") == "not_planned" else 100.0
    kotak = re.findall(r"^\s*[-*] \[([ xX])\]", s.get("body") or "", re.M)
    return 90.0 * sum(k != " " for k in kotak) / len(kotak) if kotak else 0.0


def balok(p, n=20):
    isi = round(p / 100 * n)
    return "█" * isi + "░" * (n - isi) + f" {p:.0f}%"


def rata(x):
    x = list(x)
    return sum(x) / len(x) if x else 0.0


def data_tiket(isu):
    acuan = {t["kode"]: t for t in baca_tiket()}
    hasil = []
    for s in isu:
        k = re.search(r"<!-- kode:(\S+) -->", s.get("body") or "")
        if k and k.group(1) in acuan and "pull_request" not in s:
            hasil.append({**acuan[k.group(1)], "nomor": s["number"], "status": s["state"],
                          "persen": persen(s), "selesai": s.get("closed_at"),
                          "kendala": any(l["name"] == "kendala" for l in s["labels"])})
    return hasil


def progres():
    tim, isu = baca_tim(), semua("/issues?state=all")
    tiket = data_tiket(isu)
    wajib = [t for t in tiket if not t["opsional"]]
    kini = dt.datetime.now(WIB)
    hari = os.environ.get("HARI_INI", kini.date().isoformat())
    logbook = [p for p in (urai_logbook(s) for s in isu if ada_label(s, "logbook")) if p and not p["salah"]]
    seharusnya = rata(100.0 if t["target"] < hari else 0.0 for t in wajib)

    b = ["<!-- dasbor-pkl -->", f"# Progres keseluruhan: {rata(t['persen'] for t in wajib):.0f}%", "",
         f"`{balok(rata(t['persen'] for t in wajib), 30)}`", "",
         f"Target menurut jadwal hari ini: {seharusnya:.0f}%. Tiket selesai: "
         f"{sum(t['status'] == 'closed' for t in wajib)} dari {len(wajib)}. "
         f"Diperbarui {kini:%d-%m-%Y %H:%M} WIB.", "",
         "## Per orang", "", "| Anggota | Progres | Selesai | Jam logbook |", "| --- | --- | --- | --- |"]
    for i, o in tim.items():
        punya = [t for t in wajib if t["pic"] == i]
        jam = sum(p["durasi"] for p in logbook if o["github"] and p["akun"].lower() == o["github"].lower())
        b.append(f"| {o['nama']} | `{balok(rata(t['persen'] for t in punya))}` | "
                 f"{sum(t['status'] == 'closed' for t in punya)} dari {len(punya)} | {angka(jam)} jam |")
    b += ["", "## Per bulan", "", "| Bulan | Progres | Selesai |", "| --- | --- | --- |"]
    for kunci in BULAN:
        punya = [t for t in wajib if t["bulan"] == kunci]
        b.append(f"| {NAMA_BULAN[kunci]} | `{balok(rata(t['persen'] for t in punya))}` | "
                 f"{sum(t['status'] == 'closed' for t in punya)} dari {len(punya)} |")
    b += ["", "## Capaian pengambilan data", "", "Target: 18 rekaman sampai 31 Januari, 36 rekaman sampai 14 Februari.", ""]
    b += capaian_data()
    telat = [t for t in wajib if t["status"] == "open" and t["target"] < hari]
    mentok = [t for t in tiket if t["status"] == "open" and t["kendala"]]
    b += ["", "## Perlu perhatian", ""]
    b += [f"- Lewat tenggat: #{t['nomor']} ({t['kode']}), {tim[t['pic']]['nama']}, target {tanggal(t['target'])}" for t in telat]
    b += [f"- Ada kendala: #{t['nomor']} ({t['kode']}), {tim[t['pic']]['nama']}" for t in mentok]
    if not telat and not mentok:
        b.append("Tidak ada tiket yang telat atau mentok.")
    b += ["", "## Semua tiket", "", "| Tiket | Penanggung jawab | Target | Progres |", "| --- | --- | --- | --- |"]
    for t in sorted(tiket, key=lambda t: (t["opsional"], t["target"], t["pic"])):
        b.append(f"| #{t['nomor']} {t['judul']}{' (opsional)' if t['opsional'] else ''} | "
                 f"{tim[t['pic']]['nama']} | {tanggal(t['target'])} | `{balok(t['persen'], 10)}` |")
    b += ["", "Cara hitung: tiket yang ditutup bernilai 100%. Tiket terbuka dihitung dari langkah yang "
          "tercentang, paling tinggi 90% sampai hasilnya disetujui dan tiket ditutup. Semua tiket berbobot sama. "
          "Tiket opsional tidak dihitung."]
    badan = "\n".join(b)
    dasbor = next((s for s in isu if "<!-- dasbor-pkl -->" in (s.get("body") or "")), None)
    if dasbor:
        api("PATCH", f"/issues/{dasbor['number']}", {"body": badan})
    else:
        dasbor = api("POST", "/issues", {"title": JUDUL_DASBOR, "body": badan, "labels": ["dasbor"]})
        try:
            req = urllib.request.Request(
                os.environ.get("GITHUB_GRAPHQL_URL", "https://api.github.com/graphql"), method="POST",
                data=json.dumps({"query": "mutation($i:ID!){pinIssue(input:{issueId:$i}){issue{number}}}",
                                 "variables": {"i": dasbor["node_id"]}}).encode(),
                headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json",
                         "User-Agent": "alat-pkl"})
            urllib.request.urlopen(req).read()
        except Exception as e:  # tidak fatal: dasbor bisa disematkan manual
            print("Dasbor belum tersemat:", e)
    ringkas(badan)


def angka(x):
    return f"{x:g}".replace(".", ",")


def ringkas(teks):
    print(teks)
    f = os.environ.get("GITHUB_STEP_SUMMARY")
    if f:
        with open(f, "a", encoding="utf-8") as h:
            h.write(teks + "\n\n")


# ---------- Logbook ----------
def ada_label(s, nama):
    return any(l["name"] == nama for l in s["labels"]) and "pull_request" not in s


def urai_logbook(s):
    bidang = {}
    for blok in re.split(r"^### ", (s.get("body") or "").replace("\r\n", "\n"), flags=re.M)[1:]:
        judul, _, isi = blok.partition("\n")
        isi = isi.strip()
        bidang[judul.strip()] = "" if isi == "_No response_" else isi
    if "Tanggal kegiatan" not in bidang:
        return None
    p = {"nomor": s["number"], "akun": s["user"]["login"], "salah": [], "durasi": 0.0, "tgl": None}
    p.update(tiket=bidang.get("Tiket yang dikerjakan", ""), kegiatan=bidang.get("Apa yang dikerjakan", ""),
             hasil=bidang.get("Hasilnya apa", ""), kendala=bidang.get("Kendala dan cara mengatasinya", ""),
             bukti=bidang.get("Bukti", ""))
    m = re.fullmatch(r"(\d{1,2})[-/.](\d{1,2})[-/.](\d{4})", bidang["Tanggal kegiatan"])
    try:
        p["tgl"] = dt.date(int(m[3]), int(m[2]), int(m[1]))
    except (TypeError, ValueError):
        p["salah"].append("Tanggal harus berbentuk HH-BB-TTTT, contoh 04-01-2027.")
    jam = []
    for nama in ("Jam mulai", "Jam selesai"):
        j = re.fullmatch(r"(\d{1,2})[:.](\d{2})", bidang.get(nama, ""))
        if j and int(j[1]) < 24 and int(j[2]) < 60:
            jam.append(int(j[1]) * 60 + int(j[2]))
        else:
            p["salah"].append(f"{nama} harus berbentuk JJ:MM, contoh 09:00.")
    if len(jam) == 2:
        p["jam"] = "{:02d}.{:02d} sampai {:02d}.{:02d}".format(*divmod(jam[0], 60), *divmod(jam[1], 60))
        p["mulai"] = jam[0]
        p["durasi"] = round(((jam[1] - jam[0]) % 1440) / 60, 2)
        if p["durasi"] == 0 or p["durasi"] > 12:
            p["salah"].append("Durasi harus lebih dari 0 dan paling lama 12 jam. Periksa jam mulai dan selesai.")
    return p


def cek_logbook(nomor):
    s = api("GET", f"/issues/{nomor}")
    if not ada_label(s, "logbook"):
        return
    p = urai_logbook(s)
    if p is None or p["salah"]:
        salah = p["salah"] if p else ["Isi formulir tidak terbaca. Buat ulang lewat menu Catatan harian logbook."]
        api("POST", f"/issues/{nomor}/comments", {"body": "Catatan ini belum bisa masuk logbook:\n\n" +
            "\n".join(f"- {x}" for x in salah) +
            "\n\nKlik titik tiga di kanan atas catatan, pilih Edit, perbaiki, lalu simpan."})
        if s["state"] == "closed":
            api("PATCH", f"/issues/{nomor}", {"state": "open"})
    else:
        judul = f"Logbook {p['tgl']:%d-%m-%Y} {s['user']['login']}"
        api("PATCH", f"/issues/{nomor}", {"title": judul, "state": "closed", "state_reason": "completed"})


def sel(teks):
    teks = re.sub(r"!\[[^\]]*\]\((\S+?)\)|<img[^>]*src=\"([^\"]+)\"[^>]*>",
                  lambda m: f"[gambar]({m[1] or m[2]})", teks or "")
    baris = [re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", x).strip() for x in teks.splitlines()]
    baris = [x for x in baris if x]
    gabung = " ".join(x if x[-1] in ".!?;:" or n == len(baris) - 1 else x + "." for n, x in enumerate(baris))
    return gabung.replace("|", "\\|") or "Tidak ada"


def susun_logbook(kunci):
    tim, isu = baca_tim(), semua("/issues?state=all")
    tiket = [t for t in data_tiket(isu) if not t["opsional"]]
    catatan = [p for p in (urai_logbook(s) for s in isu if ada_label(s, "logbook"))
               if p and not p["salah"] and p["tgl"].isoformat()[:7] == kunci]
    tiket.sort(key=lambda t: (t["target"], t["pic"]))
    bulan_ini = [t for t in tiket if t["bulan"] == kunci]
    b = [f"# Logbook PKL {NAMA_BULAN[kunci]}", "",
         "Proyek: Human Motion Recognition Using IMUs (MATLAB and Simulink Challenge Project nomor 232)", "",
         "## 1. Rekap bulan ini", "", "| Anggota | Peran | Hari kerja | Total jam | Tiket bulan ini selesai |",
         "| --- | --- | --- | --- | --- |"]
    for i, o in tim.items():
        c = [p for p in catatan if o["github"] and p["akun"].lower() == o["github"].lower()]
        punya = [t for t in bulan_ini if t["pic"] == i]
        b.append(f"| {o['nama']} | {o['peran']} | {len({p['tgl'] for p in c})} | {angka(sum(p['durasi'] for p in c))} | "
                 f"{sum(t['status'] == 'closed' for t in punya)} dari {len(punya)} |")
    b += ["", f"Progres tiket {NAMA_BULAN[kunci]}: {rata(t['persen'] for t in bulan_ini):.0f}%. "
          f"Progres keseluruhan proyek: {rata(t['persen'] for t in tiket):.0f}%.", "",
          "## 2. Catatan harian", ""]
    for i, o in tim.items():
        c = sorted((p for p in catatan if o["github"] and p["akun"].lower() == o["github"].lower()),
                   key=lambda p: (p["tgl"], p["mulai"]))
        b += [f"### {o['nama']}", ""]
        if not c:
            b += ["Belum ada catatan pada bulan ini.", ""]
            continue
        b += ["| No | Tanggal | Jam | Kegiatan | Hasil | Kendala dan solusi | Bukti |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
        for n, p in enumerate(c, 1):
            tik = f"({sel(p['tiket'])}) " if p["tiket"] else ""
            b.append(f"| {n} | {p['tgl']:%d-%m-%Y} | {p['jam']} ({angka(p['durasi'])} jam) | {tik}{sel(p['kegiatan'])} | "
                     f"{sel(p['hasil'])} | {sel(p['kendala'])} | {sel(p['bukti'])} |")
        b.append("")
    b += ["## 3. Capaian tiket", "", "| Tiket | Penanggung jawab | Target | Status |", "| --- | --- | --- | --- |"]
    for t in bulan_ini:
        status = "Selesai" if t["status"] == "closed" else f"Berjalan, {t['persen']:.0f}%"
        b.append(f"| {t['kode']} {t['judul']} | {tim[t['pic']]['nama']} | {tanggal(t['target'])} | {status} |")
    b += ["", "Capaian pengambilan data sampai logbook ini disusun:", ""] + capaian_data()
    ev = AKAR / f"logbook/evaluasi/{kunci}.md"
    b += ["", "## 4. Evaluasi", "", ev.read_text(encoding="utf-8").strip() if ev.exists() else "Belum diisi.", ""]
    lanjut = sorted(BULAN)[sorted(BULAN).index(kunci) + 1:][:1]
    if lanjut:
        b += [f"## 5. Rencana {NAMA_BULAN[lanjut[0]]}", "", "| Tiket | Penanggung jawab | Target |", "| --- | --- | --- |"]
        b += [f"| {t['kode']} {t['judul']} | {tim[t['pic']]['nama']} | {tanggal(t['target'])} |"
              for t in tiket if t["bulan"] == lanjut[0]] + [""]
    b += ["## Pengesahan", "", "| Ketua tim | Dosen pembimbing |", "| --- | --- |",
          f"| {tim['1']['nama']} | (nama dosen) |", "| Tanda tangan: | Tanda tangan: |", "| Tanggal: | Tanggal: |", ""]
    tujuan = AKAR / f"logbook/logbook-{kunci}.md"
    tujuan.write_text("\n".join(b), encoding="utf-8")
    kenal = {o["github"].lower() for o in tim.values()}
    asing = {p["akun"] for p in catatan if p["akun"].lower() not in kenal}
    if asing:
        ringkas("Catatan dari akun yang tidak ada di manajemen/tim.json dilewati: " + ", ".join(sorted(asing)))
    cetak(tujuan, tujuan.with_suffix(""), f"Logbook PKL {NAMA_BULAN[kunci]}", lebar=True)
    ringkas(f"Logbook {NAMA_BULAN[kunci]} selesai disusun dari {len(catatan)} catatan.")


# ---------- Laporan ----------
def laporan():
    bagian = [f.read_text(encoding="utf-8").strip() for f in sorted((AKAR / "laporan").glob("[0-9]*.md"))]
    for kunci in sorted(BULAN):
        f = AKAR / f"logbook/logbook-{kunci}.md"
        isi = f.read_text(encoding="utf-8").strip() if f.exists() else f"# Logbook PKL {NAMA_BULAN[kunci]}\n\nBelum disusun."
        bagian.append(re.sub(r"^(#+) ", r"#\1 ", isi, flags=re.M))
    gabung = AKAR / "laporan/laporan-akhir.md"
    gabung.write_text("\n\n".join(bagian) + "\n", encoding="utf-8")
    cetak(gabung, gabung.with_suffix(""), "Laporan Akhir PKL", daftar_isi=True)
    sisa = len(re.findall(r"\[ISI:", "\n".join(bagian)))
    ringkas(f"Laporan digabung. Bagian bertanda [ISI: ...] yang belum diganti: {sisa}.")


def cetak(sumber, tujuan, judul, lebar=False, daftar_isi=False):
    """Markdown menjadi DOCX dan PDF memakai pandoc dan Chrome."""
    if os.environ.get("TANPA_CETAK"):
        return
    gaya = Path(__file__).with_name("gaya.css").read_text(encoding="utf-8")
    if lebar:
        gaya += "\n@page { size: A4 landscape; }\n"
    css = sumber.parent / "_gaya.html"
    css.write_text(f"<style>\n{gaya}\n</style>", encoding="utf-8")
    html = sumber.parent / "_tmp.html"
    toc = ["--toc", "--toc-depth=2"] if daftar_isi else []
    dasar = ["pandoc", sumber.name, "-f", "gfm", "-s", "--metadata", f"title={judul}", "-V", "lang=id"]
    subprocess.run(dasar + toc + ["-t", "html5", "-H", css.name, "-o", html.name], cwd=sumber.parent, check=True)
    teks = re.sub(r'<header id="title-block-header">.*?</header>', "", html.read_text(encoding="utf-8"), flags=re.S)
    html.write_text(teks, encoding="utf-8")
    subprocess.run(["pandoc", sumber.name, "-f", "gfm", "-s", *toc, "-o", f"{tujuan.name}.docx"], cwd=sumber.parent, check=True)
    subprocess.run([os.environ.get("CHROME", "google-chrome"), "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--no-pdf-header-footer", f"--print-to-pdf={tujuan}.pdf", html.resolve().as_uri()],
                   check=True, stderr=subprocess.DEVNULL)
    html.unlink()
    css.unlink()


if __name__ == "__main__":
    perintah = sys.argv[1] if len(sys.argv) > 1 else ""
    if perintah == "siapkan":
        siapkan()
    elif perintah == "progres":
        progres()
    elif perintah == "cek-logbook":
        cek_logbook(sys.argv[2])
    elif perintah == "logbook":
        susun_logbook(sys.argv[2])
    elif perintah == "laporan":
        laporan()
    else:
        raise SystemExit(__doc__)
