---
kode: Bimo-03
judul: Ubah rekaman HP menjadi format dataset
pic: 2
minggu: 3
mulai: 2027-01-18
target: 2027-01-24
jam: 8
butuh: Bimo-02
platform: MATLAB
---

## Tujuan

Fungsi penerjemah: rekaman HP masuk, potongan 128 x 6 keluar, dengan satuan dan urutan yang sama seperti dataset. Ini jembatan antara hardware dan model.

## Langkah

- [ ] Buat `src/preprocessPhoneLog.m`:

```matlab
function X = preprocessPhoneLog(matFile, R)
% Rekaman MATLAB Mobile menjadi cell berisi window 128 x 6.
% Kolom 1:3 gyro xyz (rad/s), kolom 4:6 percepatan xyz (g).
% R = matriks 3x3 untuk membetulkan arah sumbu, bawaan: tidak diubah.
    if nargin < 2, R = eye(3); end
    S = load(matFile);
    assert(isfield(S,"Acceleration") && isfield(S,"AngularVelocity"), ...
        "Berkas harus berisi Acceleration dan AngularVelocity.")

    tt = synchronize(rapikan(S.AngularVelocity), rapikan(S.Acceleration), ...
        "regular", "linear", SampleRate=50);
    M = rmmissing(tt{:,:});
    M(:,1:3) = M(:,1:3) * R';
    M(:,4:6) = M(:,4:6) * R' / 9.80665;      % m/s^2 menjadi g

    buang = 5 * 50;                          % 5 detik awal dan akhir
    M = M(buang+1:end-buang, :);
    panjang = 128;  langkah = 64;            % 2,56 detik, overlap 50%
    n = floor((size(M,1) - panjang) / langkah) + 1;
    assert(n >= 1, "Rekaman terlalu pendek, minimal sekitar 15 detik.")
    X = cell(n, 1);
    for i = 1:n
        awal = (i-1)*langkah + 1;
        X{i} = M(awal:awal+panjang-1, :);
    end
end

function tt = rapikan(tt)
% Urutkan waktu dan buang waktu kembar
    tt = sortrows(tt);
    [~, unik] = unique(tt.Properties.RowTimes);
    tt = tt(unik, :);
end
```

- [ ] Uji dengan rekaman berdiri dari tiket [[Bimo-02]]:

```matlab
addpath("src")
X = preprocessPhoneLog("sensorlog_berdiri.mat");
size(X{1})          % harus 128 6
mean(X{1})          % kolom 4 mendekati 1, kolom lain mendekati 0
```

- [ ] Kalau nama variabel di HP kamu berbeda, sesuaikan dan tulis perubahannya di komentar
- [ ] Jelaskan ke anggota lain: kenapa percepatan dibagi 9,80665 dan kenapa 5 detik awal dibuang

## Cara tahu sudah benar

- [ ] Ukuran potongan 128 x 6
- [ ] Rata rata percepatan total sekitar 1 g: `norm(mean(X{1}(:,4:6)))`

## Yang dikumpulkan

`src/preprocessPhoneLog.m` lewat Pull Request, dengan screenshot hasil uji.
