---
kode: Keiza-06
judul: Buat alat penilai model
pic: 3
minggu: 6
mulai: 2027-02-08
target: 2027-02-14
jam: 8
butuh: Keiza-05
platform: MATLAB
---

## Tujuan

Satu fungsi penilai yang dipakai untuk semua model, supaya perbandingannya adil. Selesaikan fungsi ini paling lambat Rabu 10 Februari karena ditunggu tiket [[Sandy-06]].

Analogi: precision menjawab "dari semua yang ditebak berjalan, berapa yang benar berjalan". Recall menjawab "dari semua yang benar berjalan, berapa yang berhasil ditemukan".

## Langkah

- [ ] Buat `src/evaluateModel.m`:

```matlab
function [ringkasan, akurasi] = evaluateModel(yBenar, yTebak, judul)
    kelas = categories(yBenar);
    n = numel(kelas);
    C = zeros(n);
    for i = 1:n
        for j = 1:n
            C(i,j) = sum(yBenar == kelas{i} & yTebak == kelas{j});
        end
    end
    benar = diag(C);
    precision = benar ./ sum(C, 1)';
    recall    = benar ./ sum(C, 2);
    f1        = 2 * precision .* recall ./ (precision + recall);
    akurasi   = sum(benar) / numel(yBenar);
    ringkasan = table(string(kelas), precision, recall, f1, sum(C,2), ...
        VariableNames=["aktivitas","precision","recall","f1","jumlah"]);
    figure
    confusionchart(yBenar, yTebak, RowSummary="row-normalized");
    title(sprintf("%s, akurasi %.2f%%", judul, 100*akurasi))
end
```

- [ ] Uji dengan contoh kecil yang bisa dihitung tangan:

```matlab
a = categorical(["X";"X";"Y";"Y"]);
b = categorical(["X";"Y";"Y";"Y"]);
[r, ak] = evaluateModel(a, b, "Uji")    % akurasi 0.75, recall X 0.5, precision Y 0.6667
```

- [ ] Nilai model `ensemble_fitur` pada data tes, simpan gambar ke `laporan/gambar/cm-ensemble.png`
- [ ] Tulis arti hasilnya dalam bahasa awam, 3 sampai 5 kalimat

## Cara tahu sudah benar

- [ ] Hasil contoh kecil sama dengan hitungan tangan

## Yang dikumpulkan

`src/evaluateModel.m`, gambar, dan penjelasan.
