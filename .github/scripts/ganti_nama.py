"""Sekali pakai: mengganti kode K/D/S dan sebutan anggota menjadi Sandy, Bimo, Keiza."""
import json, re, sys, time
from pathlib import Path
A = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
from ganti_teks import ubah


def berkas():
    lewati = {"PANDUAN-LENGKAP-PKL.md", Path(__file__).name, "pkl.py"}
    for f in A.rglob("*"):
        if f.suffix in (".md", ".yml", ".csv") and f.name not in lewati and not {".git", "workflows"} & set(f.parts):
            lama = f.read_text(encoding="utf-8")
            baru = ubah(lama)
            if f.name == "00-ringkasan.md":   # urutan kolom jadwal: Sandy, Bimo, Keiza
                bagian = re.split(r"(?=^## )", baru, flags=re.M)
                bagian = [re.sub(r"^(\|[^|]*\|[^|]*\|[^|]*\|)([^|]*\|)([^|]*\|)$", r"\1\3\2", x, flags=re.M)
                          if x.startswith("## Jadwal") else x for x in bagian]
                baru = "".join(bagian)
            if baru != lama:
                f.write_text(baru, encoding="utf-8")
    pic = {"K": "1", "S": "2", "D": "3"}
    for f in sorted((A / "manajemen/tiket").glob("*.md")):
        if re.match(r"[KDS]-", f.name):
            t = re.sub(r"^pic: \d$", f"pic: {pic[f.name[0]]}", f.read_text(encoding="utf-8"), count=1, flags=re.M)
            f.write_text(t, encoding="utf-8")
            f.rename(f.with_name(ubah(f.name)))
    p = A / "manajemen/tim.json"
    tim = json.loads(p.read_text(encoding="utf-8"))
    tim = {"1": {"nama": "Sandy", "github": tim["1"]["github"], "peran": "Ketua, fleksibel di hardware, sensor, dan data"},
           "2": {"nama": "Bimo", "github": "", "peran": "Hardware dan sensor"},
           "3": {"nama": "Keiza", "github": "", "peran": "Data"}}
    p.write_text(json.dumps(tim, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    s = A / ".github/scripts/pkl.py"
    t = s.read_text(encoding="utf-8")
    for a, b in [('"ketua": ("FBCA04", "Anggota 1")', '"ketua": ("FBCA04", "Tiket Sandy")'),
                 ('"data": ("BFD4F2", "Anggota 2")', '"data": ("BFD4F2", "Tiket Keiza")'),
                 ('"sensor": ("F9D0C4", "Anggota 3")', '"sensor": ("F9D0C4", "Tiket Bimo")'),
                 ('{"1": "ketua", "2": "data", "3": "sensor"}', '{"1": "ketua", "2": "sensor", "3": "data"}'),
                 ('{"1": "2", "2": "3", "3": "1"}', '{"1": "3", "2": "1", "3": "2"}'),
                 (r"\[\[([A-Z]-\w+)\]\]", r"\[\[([A-Za-z]+-\w+)\]\]")]:
        if b not in t:
            assert t.count(a) == 1, a
            t = t.replace(a, b)
    s.write_text(t, encoding="utf-8")


def isu():
    import pkl
    tim, acuan = pkl.baca_tim(), {t["kode"]: t for t in pkl.baca_tiket()}
    kode = lambda s: (re.search(r"<!-- kode:(\S+) -->", s.get("body") or "") or [None, None])[1]
    tiket = {ubah(kode(s)): s for s in pkl.semua("/issues?state=all") if kode(s) and "pull_request" not in s}
    assert set(tiket) == set(acuan), set(acuan) ^ set(tiket)
    nomor = {k: s["number"] for k, s in tiket.items()}
    for k, s in tiket.items():
        badan = pkl.ganti_kepala(ubah(s["body"].replace("\r\n", "\n")), pkl.badan_tiket(acuan[k], tim, nomor))
        pkl.api("PATCH", f"/issues/{s['number']}", {"title": ubah(s["title"]), "body": badan})
        time.sleep(pkl.JEDA)
    for n in ("ketua", "data", "sensor"):
        pkl.api("PATCH", f"/labels/{n}", {"description": pkl.LABEL[n][1]})
    for _ in range(12):
        if {kode(s) for s in pkl.semua("/issues?state=all")} >= set(acuan):
            break
        time.sleep(5 * pkl.JEDA)
    pkl.progres()


{"berkas": berkas, "isu": isu}[sys.argv[1]]()
