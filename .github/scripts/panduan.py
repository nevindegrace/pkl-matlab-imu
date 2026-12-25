"""Menyusun ulang docs/PANDUAN-LENGKAP-PKL (md dan pdf) dari docs dan manajemen/tiket."""
import sys,re
from pathlib import Path
R=Path(__file__).resolve().parents[2]
import pkl
tim=pkl.baca_tim()
urut=["00-ringkasan","01-persiapan-ketua","02-mulai-dari-nol","03-cara-kerja-github","07-hardware","08-pengambilan-data","04-logbook","05-laporan-akhir"]
bab=[]
for n in urut: bab.append((R/f'docs/{n}.md').read_text().strip())
judul={n:re.match(r'# (.+)',b)[1] for n,b in zip(urut,bab)}; judul["06-panduan-teknis"]="docs/06-panduan-teknis.md di repo"
lampiran="""# Membuat dan mengisi repo

Repo sudah berisi semua yang dibutuhkan. Bagian ini menjelaskan isinya, supaya ketua bisa merawatnya sendiri.

| Folder | Isi |
| --- | --- |
| `docs` | Panduan tim, termasuk panduan teknis dengan penjelasan kode |
| `src`, `tests`, `models`, `data` | Kode, tes, model, dan data. Kosong di awal, diisi lewat tiket |
| `manajemen/tiket` | Sumber isi 34 tiket |
| `manajemen/tim.json` | Nama, username, dan peran anggota |
| `logbook` | Logbook bulanan dan lembar evaluasi |
| `laporan` | Kerangka lima bab dan lampiran |
| `.github` | Formulir logbook dan empat otomasi |

| Otomasi di tab Actions | Kapan berjalan | Hasil |
| --- | --- | --- |
| 1. Siapkan tiket | Ditekan ketua di awal | Label, tenggat bulanan, 34 tiket, dasbor |
| 2. Perbarui progres | Sendiri, setiap tiket atau catatan logbook berubah | Persentase per orang, per bulan, dan tiket yang telat |
| 3. Susun logbook bulanan | Ditekan di akhir bulan | Logbook MD, PDF, dan DOCX |
| 4. Gabung laporan akhir | Ditekan di akhir Maret | Laporan MD, PDF, dan DOCX |

Persentase dihitung dari langkah yang dicentang. Tiket terbuka paling tinggi 90%, dan menjadi 100% setelah hasilnya disetujui dan tiket ditutup."""
bab.insert(1,lampiran)
tk=pkl.baca_tiket()
def tiket(t):
    b=pkl.badan_tiket(t,tim)
    b=re.sub(r'<!--.*?-->\n','',b)
    b=re.sub(r'\n## Penutup tiket.*',"",b,flags=re.S)
    b=re.sub(r'^## ','### ',b,flags=re.M)
    b=b.replace(f"{pkl.WEB}/{pkl.REPO}/blob/main/","")
    return f"## {t['kode']} {t['judul']}\n\n{b.strip()}"
for k,(n,_) in pkl.BULAN.items():
    pilih=[t for t in tk if t['bulan']==k and not t['opsional']]
    pilih.sort(key=lambda t:(t['pic'],t['target']))
    ket={"2027-01":"Setiap tiket ditutup dengan tiga langkah yang sama: hasil masuk GitHub atau bukti diunggah, peninjau menyetujui, dan logbook diisi. Ketiga langkah itu tercantum di setiap tiket di GitHub."}.get(k,"Penutup setiap tiket sama seperti bulan Januari.")
    bab.append(f"# Tiket {pkl.NAMA_BULAN[k]}\n\n{ket}\n\n"+"\n\n".join(map(tiket,pilih)))
bab.append("# Tiket opsional\n\n"+"\n\n".join(tiket(t) for t in tk if t['opsional']))
tek=(R/'docs/06-panduan-teknis.md').read_text(); s=tek[tek.index('## Daftar sumber belajar'):]
bab.append(re.sub(r'^##(#*) ',r'#\1 ',s,flags=re.M).strip())
isi="\n\n".join(bab)
isi=re.sub(r'\[([^\]]+)\]\(docs/([\w-]+)\.md\)',lambda m:f"{m[1]} (bab {judul[m[2]]})" if m[2]!="06-panduan-teknis" else f"{m[1]} (`docs/06-panduan-teknis.md` di repo)",isi)
def slug(x): return re.sub(r'\s','-',re.sub(r'[^\w\s-]','',x.lower()).strip())
toc=["## Daftar isi",""]
for m in re.finditer(r'^(#|##) (.+)$',re.sub(r'```.*?```','',isi,flags=re.S),flags=re.M):
    if m[1]=='#': toc.append(f"- [{m[2]}](#{slug(m[2])})")
    elif re.match(r'(Sandy|Bimo|Keiza)-\d\d',m[2]): toc.append(f"  - [{m[2]}](#{slug(m[2])})")
kepala,sisa=isi.split("\n",1)
isi=kepala+"\n\nMATLAB and Simulink Challenge Project nomor 232. Pelaksanaan 4 Januari sampai 31 Maret 2027 oleh tiga anggota. Disusun 25 Desember 2026.\n\nRepo: https://github.com/nevindegrace/pkl-matlab-imu\n"+sisa
i=isi.index("\n# ")
isi=isi[:i]+"\n\n"+"\n".join(toc)+"\n"+isi[i:]
o=R/'docs/PANDUAN-LENGKAP-PKL.md'; o.write_text(isi+"\n")
pkl.cetak(o,o.with_suffix(""),"Rancangan PKL")
(R/'docs/PANDUAN-LENGKAP-PKL.docx').unlink()
