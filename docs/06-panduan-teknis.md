# Panduan teknis

Penjelasan lebih dalam tentang data, model, dan rekaman HP, sebagai bacaan pendamping tiket. Kalau ada kode yang berbeda antara halaman ini dan tiket, ikuti tiket. Kode di sini belum dijalankan oleh penyusun panduan, jadi selalu cocokkan ukuran data dengan yang tertulis.

### Langkah 1: Akun dan registrasi

1. Buka mathworks.com, pilih Sign In lalu Create Account, daftar dengan email UB.
2. Setelah verifikasi email, buka My Account. Kalau ada lisensi atas nama universitas, kamu bisa langsung unduh MATLAB.
3. Kalau tidak ada, pakai MATLAB Online basic (gratis, 20 jam per bulan) untuk fase awal dan simpan trial 30 hari untuk fase deep learning.
4. Buka halaman proyek, klik form register, isi dengan email yang sama. Simpan email konfirmasinya.

### Langkah 2: Pasang MATLAB di MacBook

1. Di mathworks.com buka Downloads, pilih rilis terbaru untuk macOS Apple silicon.
2. Buka file unduhan, jalankan installer, login, pilih lisensi.
3. Di daftar produk, centang hanya MATLAB, Statistics and Machine Learning Toolbox, Deep Learning Toolbox, dan Signal Processing Toolbox supaya hemat ruang.
4. Kalau installer meminta Java runtime, ikuti petunjuk di halaman MATLAB on Apple Silicon Macs milik MathWorks.
5. Buka MATLAB, lalu ketik perintah ini di Command Window untuk melihat toolbox yang terpasang:

```matlab
ver
```

Kebutuhan resmi untuk Mac (rilis R2025b): RAM minimum 8 GB dan disarankan 16 GB, ruang 4 sampai 6 GB untuk instalasi tipikal. Akselerasi GPU tidak tersedia di macOS, jadi training berjalan di CPU; itu cukup untuk dataset sekecil ini.

Tanpa instalasi: buka matlab.mathworks.com untuk MATLAB Online.

### Langkah 3: Git dan repositori

Buka Terminal dengan menekan Command dan Spasi, ketik Terminal, lalu Enter. Jalankan baris berikut satu per satu:

```bash
git --version
git config --global user.name "Nama Kamu"
git config --global user.email "email-github-kamu"
```

Kalau muncul jendela yang menawarkan pemasangan developer tools, pilih Install lalu ulangi.

Membuat repo dari template resmi:

1. Buka github.com/robertogl/ProjectSolution, klik Use this template, lalu Create a new repository.
2. Beri nama (misalnya pkl-matlab-imu), pilih Public, klik Create.
3. Di repo baru, klik Add file, Create new file, ketik LICENSE sebagai nama file, klik Choose a license template, pilih MIT, lalu commit.

Menyalin repo ke laptop. Cara termudah adalah GitHub Desktop (File, Clone repository) karena login diurus aplikasinya; GitHub tidak menerima password akun biasa untuk push dari Terminal. Lewat Terminal:

```bash
cd ~/Documents
git clone https://github.com/USERNAME/pkl-matlab-imu.git
cd pkl-matlab-imu
mkdir -p src data/sample models docs tests
```

Buat file .gitignore di folder repo dengan isi:

```
UCI HAR Dataset/
*.zip
*.asv
.DS_Store
```

Buat juga file .gitattributes supaya file biner MATLAB tidak rusak (anjuran dokumentasi MathWorks):

```
*.mlx -crlf -diff -merge
*.mat -crlf -diff -merge
```

Siklus harian setiap selesai satu bagian kerja:

```bash
git add .
git commit -m "Tambah fungsi loadUciHar"
git push
```

Analogi: commit itu seperti tombol save point di game, dan push mengunggah save point itu ke GitHub. Commit kecil dan sering juga menjadi bukti proses kerja kamu.

### Langkah 4: Unduh dan pahami dataset UCI HAR

Unduh dari [halaman UCI](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones) (58,2 MB). Hasil unduhan berisi UCI HAR Dataset.zip di dalamnya, jadi ekstrak dua kali, lalu letakkan folder UCI HAR Dataset di dalam folder repo (sudah diabaikan Git lewat .gitignore).

| Hal | Nilai |
| --- | --- |
| Peserta | 30 orang, usia 19 sampai 48 tahun |
| Perangkat | Samsung Galaxy S II di pinggang |
| Aktivitas dan nomor label | 1 WALKING, 2 WALKING_UPSTAIRS, 3 WALKING_DOWNSTAIRS, 4 SITTING, 5 STANDING, 6 LAYING |
| Sensor | Accelerometer dan gyroscope 3 sumbu, 50 Hz |
| Window | 2,56 detik, overlap 50%, 128 sampel per window |
| Pembagian | 70% peserta untuk train (7352 window), 30% untuk test (2947 window) |
| Fitur siap pakai | 561 fitur per window, sudah dinormalisasi ke rentang -1 sampai 1 |
| Satuan sinyal mentah | Percepatan dalam g, kecepatan sudut dalam rad/detik |
| Lisensi | CC BY 4.0; wajib mencantumkan sumber dan paper Anguita dkk. 2013 |

Isi folder yang dipakai:

```
UCI HAR Dataset/
  README.txt, features_info.txt, features.txt, activity_labels.txt
  train/
    X_train.txt          561 fitur per window
    y_train.txt          label 1 sampai 6
    subject_train.txt    nomor peserta
    Inertial Signals/    9 file sinyal mentah, tiap baris 128 angka
      body_acc_x_train.txt   (juga y, z)
      body_gyro_x_train.txt  (juga y, z)
      total_acc_x_train.txt  (juga y, z)
  test/                  susunan sama, akhiran _test
```

total_acc adalah percepatan asli dari sensor (termasuk gravitasi). body_acc adalah total_acc dikurangi gravitasi, yang dipisahkan pembuat dataset dengan filter low pass Butterworth 0,3 Hz.

Analogi: rekaman panjang tiap orang dipotong menjadi klip 2,56 detik, dan tiap klip diberi satu label. Satu baris di file sama dengan satu klip.

### Langkah 5: Muat dan lihat datanya

Di MATLAB, klik New Script, tempel fungsi ini, simpan sebagai src/loadUciHar.m:

```matlab
function data = loadUciHar(rootDir, split)
% Memuat UCI HAR. split = "train" atau "test".
% data.features  N x 561
% data.labels    N x 1 categorical
% data.subjects  N x 1
% data.signals   N x 128 x 9
    baca = @(f) readmatrix(f, FileType="text", Delimiter=" ", ...
        ConsecutiveDelimitersRule="join", LeadingDelimitersRule="ignore");

    folder = fullfile(rootDir, split);
    data.features = baca(fullfile(folder, "X_" + split + ".txt"));
    y             = baca(fullfile(folder, "y_" + split + ".txt"));
    data.subjects = baca(fullfile(folder, "subject_" + split + ".txt"));

    namaAktivitas = ["WALKING","WALKING_UPSTAIRS","WALKING_DOWNSTAIRS", ...
                     "SITTING","STANDING","LAYING"];
    data.labels = categorical(y, 1:6, namaAktivitas);

    kanal = ["body_acc_x","body_acc_y","body_acc_z", ...
             "body_gyro_x","body_gyro_y","body_gyro_z", ...
             "total_acc_x","total_acc_y","total_acc_z"];
    N = numel(y);
    data.signals = zeros(N, 128, numel(kanal));
    for k = 1:numel(kanal)
        f = fullfile(folder, "Inertial Signals", kanal(k) + "_" + split + ".txt");
        data.signals(:,:,k) = baca(f);
    end
end
```

Lalu di script lain (misalnya src/eksplorasi.m), jalankan dari folder repo:

```matlab
addpath("src")
train = loadUciHar("UCI HAR Dataset", "train");
test  = loadUciHar("UCI HAR Dataset", "test");

size(train.features)      % harus 7352 561
size(train.signals)       % harus 7352 128 9
summary(train.labels)     % jumlah window per aktivitas

% satu contoh window per aktivitas, kanal 7 sampai 9 = total_acc x, y, z
aktivitas = categories(train.labels);
figure
tiledlayout(3,2)
for i = 1:numel(aktivitas)
    idx = find(train.labels == aktivitas{i}, 1);
    nexttile
    plot(squeeze(train.signals(idx,:,7:9)))
    title(aktivitas{i}, Interpreter="none")
    xlabel("sampel"); ylabel("g")
end

% sumbu mana yang membawa gravitasi saat berdiri?
berdiri = train.labels == "STANDING";
squeeze(mean(train.signals(berdiri,:,7:9), [1 2]))
```

Baris terakhir mencetak rata rata x, y, z saat berdiri. Sumbu yang nilainya mendekati 1 g adalah sumbu yang searah gravitasi di dataset. Catat hasilnya, karena di Langkah 9 HP kamu harus dipasang dengan sumbu yang sama menghadap ke arah yang sama.

Kalau ukuran yang keluar tidak sama dengan komentar di atas, berhenti dan perbaiki dulu cara membaca filenya sebelum lanjut.

### Langkah 6: Baseline dengan 561 fitur siap pakai

Baseline adalah patokan: model sederhana yang angkanya dipakai untuk menilai apakah model berikutnya memang lebih baik. Analogi: sebelum membeli sepatu lari mahal, catat dulu waktu lari kamu dengan sepatu biasa.

```matlab
rng(1)                                  % supaya hasil bisa diulang
Xtr = train.features;  ytr = train.labels;
Xte = test.features;   yte = test.labels;

mdlKnn = fitcknn(Xtr, ytr, NumNeighbors=5, Standardize=true);
mdlSvm = fitcecoc(Xtr, ytr, ...
    Learners=templateSVM(KernelFunction="linear", Standardize=true));
mdlEns = fitcensemble(Xtr, ytr, Method="Bag", NumLearningCycles=100);

model = {mdlKnn, mdlSvm, mdlEns};
nama  = ["KNN", "SVM linear", "Bagged trees"];
for i = 1:numel(model)
    pred = predict(model{i}, Xte);
    fprintf("%s: akurasi tes %.2f%%\n", nama(i), 100*mean(pred == yte));
end

figure
confusionchart(yte, predict(mdlSvm, Xte), RowSummary="row-normalized")
```

Cara membaca confusion matrix: baris adalah aktivitas sebenarnya, kolom adalah tebakan model. Kotak di luar diagonal menunjukkan aktivitas yang tertukar. Perhatikan pasangan SITTING dan STANDING, karena keduanya sama sama diam.

Ketik `classificationLearner` di Command Window untuk mencoba banyak model lewat tampilan klik, lalu bandingkan dengan hasil kode kamu.

Karena data tes berasal dari orang yang berbeda dengan data latih, angka akurasi tes ini sudah mengukur kemampuan model pada orang baru.

### Langkah 7: Fitur buatan sendiri dari sinyal mentah

Ini langkah kunci yang sering terlewat: rekaman HP kamu nanti tidak datang dengan 561 fitur siap pakai. Jadi model yang bisa dipakai di data HP hanya dua jenis, yaitu model klasik dengan fitur yang kamu hitung sendiri, atau model deep learning yang membaca sinyal mentah. Fungsi di bawah menjadi jembatannya.

Simpan sebagai src/extractFeatures.m:

```matlab
function F = extractFeatures(signals)
% signals: N x 128 x C   ->   F: N x (4*C)
% Per kanal: rata rata, simpangan baku, RMS, rentang
    N = size(signals, 1);
    rata    = reshape(mean(signals, 2),            N, []);
    simp    = reshape(std(signals, 0, 2),          N, []);
    akar    = reshape(sqrt(mean(signals.^2, 2)),   N, []);
    rentang = reshape(max(signals, [], 2) - min(signals, [], 2), N, []);
    F = [rata, simp, akar, rentang];
end
```

Pakai enam kanal yang juga tersedia dari HP (kanal 4 sampai 9: gyro dan total_acc):

```matlab
kanal = 4:9;
Ftr = extractFeatures(train.signals(:,:,kanal));
Fte = extractFeatures(test.signals(:,:,kanal));

mdlFitur = fitcensemble(Ftr, ytr, Method="Bag", NumLearningCycles=100);
akurasiFitur = mean(predict(mdlFitur, Fte) == yte)

save(fullfile("models","ensemble_fitur.mat"), "mdlFitur", "kanal")
```

Arti tiap fitur: rata rata menangkap arah gravitasi (postur), simpangan baku dan rentang menangkap seberapa keras gerakannya, RMS menangkap energi sinyal. Submission EdgeHAR yang diterima MathWorks hanya memakai rata rata dan simpangan baku dan tetap lolos, jadi fitur sederhana sudah cukup sebagai awal.

Tulis hasilnya di tabel README: model, fitur yang dipakai, akurasi tes.

### Langkah 8: Deep learning dari sinyal mentah

Analogi dari NLP yang sudah kamu pelajari: satu window itu seperti satu kalimat berisi 128 token, dan tiap token adalah vektor 6 atau 9 angka sensor (mirip embedding). 1D CNN bekerja seperti detektor n gram yang mencari pola pendek, misalnya satu hentakan langkah. BiLSTM membaca urutan dari dua arah seperti RNN yang kamu kenal. Tugasnya klasifikasi kalimat: satu window masuk, satu label keluar.

Sebelum menulis sendiri, buka dan jalankan contoh resmi Sequence Classification Using 1-D Convolutions di MATLAB kamu, lalu cocokkan format datanya dengan kode di bawah, karena format bisa berbeda antar rilis.

Siapkan data:

```matlab
% N x 128 x C  ->  cell N x 1, tiap sel 128 x C (waktu x kanal)
keCell = @(S) squeeze(num2cell(permute(S, [2 3 1]), [1 2]));

kanalDipakai = 4:9;        % 6 kanal yang ada di HP; pakai 1:9 untuk varian 9 kanal
XTrainAll = keCell(train.signals(:,:,kanalDipakai));
XTest     = keCell(test.signals(:,:,kanalDipakai));
TTrainAll = train.labels;
TTest     = test.labels;

% validasi diambil per orang, bukan acak per window
subjekTrain = unique(train.subjects);
subjekVal   = subjekTrain(end-3:end);
isVal  = ismember(train.subjects, subjekVal);
XTrain = XTrainAll(~isVal);   TTrain = TTrainAll(~isVal);
XVal   = XTrainAll(isVal);    TVal   = TTrainAll(isVal);
```

Kenapa validasi per orang: window bertetangga saling tumpang tindih 50%, jadi kalau diacak per window, potongan yang hampir sama bisa masuk ke data latih dan validasi sekaligus dan akurasinya terlihat lebih bagus dari kenyataan.

Bangun dan latih 1D CNN (arsitektur mengikuti contoh resmi MathWorks):

```matlab
numChannels = numel(kanalDipakai);
classNames  = categories(TTrain);

layers = [
    sequenceInputLayer(numChannels, Normalization="zscore")
    convolution1dLayer(5, 32, Padding="causal")
    reluLayer
    layerNormalizationLayer
    convolution1dLayer(5, 64, Padding="causal")
    reluLayer
    layerNormalizationLayer
    globalAveragePooling1dLayer
    fullyConnectedLayer(numel(classNames))
    softmaxLayer];

options = trainingOptions("adam", ...
    MaxEpochs=30, ...
    MiniBatchSize=64, ...
    InitialLearnRate=0.001, ...
    Shuffle="every-epoch", ...
    ValidationData={XVal, TVal}, ...
    Plots="training-progress", ...
    Metrics="accuracy", ...
    Verbose=false);

net = trainnet(XTrain, TTrain, layers, "crossentropy", options);
```

Uji dan simpan:

```matlab
scores  = minibatchpredict(net, XTest);
YPred   = scores2label(scores, classNames);
akurasi = mean(YPred == TTest)

figure
confusionchart(TTest, YPred, RowSummary="row-normalized")

save(fullfile("models","cnn1d_6kanal.mat"), "net", "classNames", "kanalDipakai")
```

Varian BiLSTM, cukup ganti layers lalu latih dengan cara yang sama:

```matlab
layersLstm = [
    sequenceInputLayer(numChannels, Normalization="zscore")
    bilstmLayer(100, OutputMode="last")
    dropoutLayer(0.3)
    fullyConnectedLayer(numel(classNames))
    softmaxLayer];
```

Penjelasan singkat tiap bagian:

| Bagian | Fungsinya |
| --- | --- |
| Normalization zscore | Menyamakan skala tiap kanal memakai statistik data latih |
| convolution1dLayer(5, 32) | 32 detektor pola sepanjang 5 sampel (0,1 detik) |
| globalAveragePooling1dLayer | Merangkum seluruh window menjadi satu vektor |
| fullyConnectedLayer dan softmaxLayer | Mengubah vektor menjadi peluang untuk 6 aktivitas |
| OutputMode last pada BiLSTM | Hanya keluaran akhir urutan yang dipakai, karena satu window satu label |

Patokan: submission 1D CNN yang diterima MathWorks pada Juli 2026 melaporkan 91,92% di data tes UCI HAR dengan 9 kanal, 15 epoch, dan training di satu CPU. Angka kamu tidak harus lebih tinggi, tetapi harus bisa kamu jelaskan.

Catat setiap percobaan di tabel: kanal, arsitektur, epoch, learning rate, akurasi validasi, akurasi tes. Nilai hyperparameter di atas adalah titik awal, bukan angka resmi.

### Langkah 9: Rekam data dengan MATLAB Mobile

Pengaturan di aplikasi:

1. Buka MATLAB Mobile, login, masuk ke menu Sensors.
2. Di pengaturan sensor, pastikan data disimpan sebagai log (bukan stream), isi Sample rate dengan 50, dan nyalakan Auto Upload. Log akan masuk ke folder MobileSensorData di MATLAB Drive.
3. Nyalakan sakelar Acceleration dan Angular Velocity saja.
4. Tekan Start untuk mulai merekam dan Stop untuk berhenti. Nama file bawaan berawalan sensorlog diikuti tanggal dan jam.

Yang perlu disamakan dengan dataset:

| Hal | Dataset UCI HAR | MATLAB Mobile | Yang kamu lakukan |
| --- | --- | --- | --- |
| Sampling | 50 Hz | Bisa diatur sampai 100 Hz; di Android kadang tidak persis | Atur 50, lalu resample di kode |
| Percepatan | Satuan g | Satuan m/s^2 | Bagi dengan 9,80665 |
| Gyroscope | rad/detik | rad/detik | Tidak diubah |
| Posisi | Pinggang | Bebas | Pasang di pinggang dengan strap |
| Arah sumbu | Hasil cek di Langkah 5 | X ke kanan, Y ke atas, Z keluar dari layar | Putar HP sampai sumbu gravitasinya sama |

Cara cek arah sumbu: letakkan HP telentang di meja, nilai Z akan sekitar +9,81. Berdirikan HP, lalu lihat sumbu mana yang berubah menjadi sekitar 9,81. Pasang HP di pinggang sehingga sumbu yang membawa gravitasi sama dengan temuan kamu di Langkah 5.

Protokol rekaman:

1. Rekam uji coba 1 menit dulu dan pastikan filenya terbaca di MATLAB sebelum merekam semuanya.
2. Satu file untuk satu aktivitas, supaya labelnya jelas. Minimal dua sesi per aktivitas, satu sampai dua menit per sesi.
3. Mulai merekam, pasang HP, diam 5 detik, lakukan aktivitas, diam 5 detik, lalu berhenti. Bagian awal dan akhir akan dibuang di kode.
4. Ganti nama file menjadi jelas, misalnya jalan_sesi1.mat, dan catat di tabel: file, aktivitas, waktu, posisi HP.
5. Untuk tangga: berjalan pelan, satu tangan bebas untuk berpegangan, HP terikat kuat.

File dari MATLAB Drive bisa dibuka langsung di MATLAB Online, atau diunduh dari drive.mathworks.com ke folder data di repo.

### Langkah 10: Samakan format lalu uji model

Cek dulu isi satu file:

```matlab
whos("-file", "jalan_sesi1.mat")     % harus ada Acceleration dan AngularVelocity
S = load("jalan_sesi1.mat");
head(S.Acceleration)                  % lihat nama kolom dan waktunya
```

Simpan fungsi ini sebagai src/preprocessPhoneLog.m. Sesuaikan kalau nama variabel di file kamu berbeda dari hasil whos:

```matlab
function X = preprocessPhoneLog(matFile)
% Mengubah satu rekaman MATLAB Mobile menjadi window 128 x 6.
% Urutan kanal: gyro x,y,z lalu total_acc x,y,z (sama dengan kanal 4:9 dataset)
    S = load(matFile);

    % gabungkan dua sensor ke satu garis waktu 50 Hz yang rapi
    tt = synchronize(S.AngularVelocity, S.Acceleration, ...
        "regular", "linear", SampleRate=50);
    M = rmmissing(tt{:,:});               % kolom 1:3 gyro, 4:6 percepatan
    M(:,4:6) = M(:,4:6) / 9.80665;        % m/s^2 -> g

    buang = 5 * 50;                       % 5 detik awal dan akhir
    M = M(buang+1:end-buang, :);

    panjang = 128;  langkah = 64;         % 2,56 detik, overlap 50%
    nWin = floor((size(M,1) - panjang) / langkah) + 1;
    X = cell(nWin, 1);
    for i = 1:nWin
        awal = (i-1)*langkah + 1;
        X{i} = M(awal:awal+panjang-1, :);
    end
end
```

Jalankan model 6 kanal ke rekaman berjalan:

```matlab
load(fullfile("models","cnn1d_6kanal.mat"), "net", "classNames")

X = preprocessPhoneLog(fullfile("data","jalan_sesi1.mat"));
YPred = scores2label(minibatchpredict(net, X), classNames);

akurasiJalan = mean(YPred == "WALKING")
figure
histogram(YPred)
title("Prediksi untuk rekaman berjalan")
```

Ulangi untuk tiap file dan buat tabel akurasi per aktivitas.

Kalau hasilnya jelek, urutan pemeriksaannya:

1. Plot satu window dari HP berdampingan dengan satu window dataset untuk aktivitas yang sama. Skala dan sumbu gravitasinya harus mirip.
2. Kalau sumbunya tertukar, ubah urutan atau tanda kolom di fungsi (misalnya menukar kolom x dan y), jangan mengubah modelnya dulu.
3. Ingat bahwa sinyal dataset sudah melewati filter derau, sedangkan rekaman kamu belum. Selisih kecil itu wajar.

Pelajaran dari submission EdgeHAR yang diterima: aktivitas dinamis seperti lari tetap terdeteksi walau arah HP berbeda, sedangkan postur diam seperti berdiri sering salah karena bergantung pada arah gravitasi. Mereka menuliskan keterbatasan itu apa adanya di README, dan tetap diterima. Jadi akurasi yang turun bukan kegagalan selama kamu menganalisisnya.

Opsional untuk varian 9 kanal, pisahkan gravitasi seperti pembuat dataset (orde filter 3 adalah pilihan awal, butuh Signal Processing Toolbox):

```matlab
[b, a]    = butter(3, 0.3/(50/2));      % low pass 0,3 Hz
gravitasi = filtfilt(b, a, totalAcc);   % totalAcc: T x 3 dalam g
bodyAcc   = totalAcc - gravitasi;
```

### Langkah 11: Kemas menjadi repo yang jalan sekali klik

Reviewer tidak akan mengunduh dataset lengkap atau melatih ulang model. Mereka membuka satu file, menekan Run, dan mengharapkan hasil muncul. Jadi siapkan sampel kecil dan model jadi.

Buat sampel kecil dari data tes (jalankan sekali):

```matlab
rng(1)
idx = randperm(numel(TTest), 300);
XSample = XTest(idx);
TSample = TTest(idx);
save(fullfile("data","sample","uci_sample.mat"), "XSample", "TSample")
```

Salin juga satu atau dua rekaman HP ke data/sample.

Buat entry point: di MATLAB pilih New lalu Live Script, simpan sebagai main.mlx di folder utama repo, isi dengan:

```matlab
%% 1. Persiapan
addpath("src")
load(fullfile("models","cnn1d_6kanal.mat"), "net", "classNames")

%% 2. Demo pada sampel UCI HAR
S = load(fullfile("data","sample","uci_sample.mat"));
YPred = scores2label(minibatchpredict(net, S.XSample), classNames);
fprintf("Akurasi pada sampel UCI HAR: %.2f%%\n", 100*mean(YPred == S.TSample))
figure
confusionchart(S.TSample, YPred)

%% 3. Demo pada rekaman HP sendiri
X = preprocessPhoneLog(fullfile("data","sample","jalan_sesi1.mat"));
YHp = scores2label(minibatchpredict(net, X), classNames);
figure
histogram(YHp)
title("Prediksi untuk rekaman berjalan")
```

Buat tes cepat di tests/verifyPipeline.m (ambang 0,85 hanya contoh, sesuaikan dengan hasil kamu):

```matlab
addpath("src")
S = load(fullfile("data","sample","uci_sample.mat"));
load(fullfile("models","cnn1d_6kanal.mat"), "net", "classNames")
YPred = scores2label(minibatchpredict(net, S.XSample), classNames);
akurasi = mean(YPred == S.TSample);
assert(akurasi >= 0.85, "Akurasi %.2f di bawah ambang", akurasi)
disp("PASS")
```

Uji seperti reviewer, di salinan bersih:

```bash
cd ~/Desktop
git clone https://github.com/USERNAME/pkl-matlab-imu.git uji-bersih
```

Buka main.mlx dari folder uji-bersih, tekan Run. Kalau ada error karena file hilang atau path, perbaiki di repo asli, push, lalu ulangi.

Susunan akhir repo:

```
pkl-matlab-imu/
  main.mlx
  README.md
  LICENSE
  .gitignore, .gitattributes
  src/      loadUciHar.m, extractFeatures.m, preprocessPhoneLog.m, trainCnn.m, evaluateModel.m
  models/   cnn1d_6kanal.mat, ensemble_fitur.mat
  data/sample/   uci_sample.mat, jalan_sesi1.mat
  tests/    verifyPipeline.m
  docs/     laporan singkat, gambar hasil
```

### Langkah 12: README dan submission

README mengikuti judul di template resmi, ditambah beberapa bagian yang dipakai submission yang lolos:

| Bagian | Isi |
| --- | --- |
| Judul | Solution to MATLAB and Simulink Challenge project 232 Human Motion Recognition Using IMUs, dengan link program dan link deskripsi proyek |
| Project details | Masalah, data, pendekatan (fitur, model), alasan pilihan desain |
| How to run | Versi MATLAB, daftar toolbox, langkah clone, buka main.mlx, tekan Run, cara menjalankan tes |
| Demo/Results | Tabel akurasi tiap model, confusion matrix, hasil pada data HP, gambar atau video |
| Limitations | Hal yang belum berhasil, misalnya kepekaan terhadap arah HP |
| Reference | Paper dan link dataset UCI HAR, contoh MathWorks yang dipakai |
| AI assistance | Alat AI yang dipakai dan untuk apa, serta pernyataan bahwa semua kode sudah ditinjau, diuji, dan dipahami |

Contoh kalimat catatan AI, tulis ulang sesuai yang benar benar terjadi:

> Generative AI (Claude) was used to explain concepts, suggest the initial structure of the data loading and preprocessing functions, and help debug. All code was reviewed, tested, and understood before inclusion, per the program's Generative AI Guidelines.

Pemeriksaan terakhir sebelum submit:

- [ ] Repo publik, LICENSE MIT ada
- [ ] main.mlx jalan di salinan bersih tanpa edit
- [ ] Model jadi dan sampel data ada di repo, dataset lengkap hanya lewat link
- [ ] README lengkap dan hasilnya sama dengan yang keluar dari kode
- [ ] Kamu bisa menjelaskan setiap fungsi tanpa melihat catatan

Lalu buka halaman proyek, klik form submit, isi dengan email yang sama seperti saat register, dan cantumkan link repo. Simpan screenshot halaman konfirmasi untuk dosen.


## Daftar sumber belajar

Semua bahan di bawah gratis diakses, kecuali yang diberi catatan. Urutannya mengikuti urutan pengerjaan.

### Halaman resmi proyek

| Resource | Dipakai untuk |
| --- | --- |
| [Deskripsi proyek 232](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/tree/main/projects/Human%20Motion%20Recognition%20Using%20IMUs) | Requirement yang dinilai reviewer |
| [Form register](https://www.mathworks.com/academia/student-challenge/mathworks-excellence-in-innovation-signup.html?tfa_1=Human%20Motion%20Recognition%20Using%20IMUs&tfa_2=232) | Mendaftarkan niat mengerjakan |
| [Form submission](https://www.mathworks.com/academia/student-challenge/mathworks-excellence-in-innovation-submission-form.html?tfa_1=Human%20Motion%20Recognition%20Using%20IMUs&tfa_2=232) | Mengirim link repo untuk direview |
| [Wiki program](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/wiki) | Alur, tenggat 4 bulan, daftar reward |
| [Submission dan Repository Guidelines](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/wiki/Submission-Instructions-&-Project-Repository-Guidelines) | Checklist struktur repo |
| [Generative AI Guidelines](https://github.com/mathworks/MATLAB-Simulink-Challenge-Project-Hub/wiki/Generative-AI-Guidelines) | Aturan pemakaian AI |
| [Template repo ProjectSolution](https://github.com/robertogl/ProjectSolution) | Titik awal repo dan judul bagian README |
| [Forum diskusi proyek](https://github.com/mathworks/MathWorks-Excellence-in-Innovation/discussions/66) | Bertanya ke engineer MathWorks |

### Kursus interaktif gratis (Onramp)

Menurut FAQ MathWorks, semua kursus Onramp gratis untuk siapa pun yang punya akun MathWorks; kursus lain di luar Onramp butuh langganan. Semua bisa dibuka dari [MATLAB Academy](https://matlabacademy.mathworks.com/).

| Kursus | Kapan | Catatan |
| --- | --- | --- |
| MATLAB Onramp | Minggu 1 | Dasar sintaks, array, plot |
| Machine Learning Onramp | Minggu 4 | Klasifikasi, sejalan dengan Langkah 6 |
| [Signal Processing Onramp](https://matlabacademy.mathworks.com/details/signal-processing-onramp/signalprocessing) | Kapan saja, tambahan | Spektrum dan filter, berguna untuk fitur dan pemisahan gravitasi |
| [Deep Learning Onramp](https://matlabacademy.mathworks.com/details/deep-learning-onramp/deeplearning) | Minggu 5 | Contohnya klasifikasi gambar; konsep training tetap terpakai |

[FAQ kursus online MathWorks](https://www.mathworks.com/learn/training/online-courses-faq.html)

### Dokumentasi dan contoh MATLAB

| Resource | Dipakai untuk |
| --- | --- |
| [Human Activity Learning](https://www.mathworks.com/matlabcentral/mlc-downloads/downloads/submissions/50232/versions/9/previews/MachineLearningMadeEasy_FEX/HumanActivity/html/Human_Activity_Learning.html) | Contoh awal yang disebut di deskripsi proyek |
| [Human Activity Recognition Using Signal Feature Extraction and Machine Learning](https://www.mathworks.com/help/signal/ug/human-activity-recognition-using-signal-feature-extraction-and-machine-learning.html) | Ekstraksi fitur waktu dan frekuensi lalu SVM, dari sinyal accelerometer HP |
| [Human Activity Recognition Simulink Model for Smartphone Deployment](https://www.mathworks.com/help/stats/human-activity-recognition-simulink-model-for-deployment.html) | Alur Classification Learner sampai model di HP, bahan nilai tambah |
| [Sequence Classification Using 1-D Convolutions](https://www.mathworks.com/help/deeplearning/ug/sequence-classification-using-1-d-convolutions.html) | Dasar arsitektur 1D CNN di Langkah 8 |
| [Sequence Classification Using Deep Learning](https://www.mathworks.com/help/nnet/examples/classify-sequence-data-using-lstm-networks.html) | Dasar BiLSTM di Langkah 8 |
| [Sequence-to-Sequence Classification Using 1-D Convolutions](https://www.mathworks.com/help/deeplearning/ug/sequence-to-sequence-classification-using-1-d-convolutions.html) | Contoh aktivitas dari accelerometer HP dengan label per waktu, bahan lanjutan |
| [Sensor Data Collection with MATLAB Mobile](https://www.mathworks.com/help/matlabmobile/ug/sensor-data-collection-with-matlab-mobile.html) | Pengaturan sensor, log, unggah ke MATLAB Drive, arah sumbu |
| [Stream Sensor Data with MATLAB Object Properties](https://www.mathworks.com/help/matlabmobile/ug/stream-sensor-data-with-mobiledev-logging-property.html) | Objek mobiledev, satuan, sample rate, bahan demo real time |
| [readMobileSensorData](https://www.mathworks.com/help/matlab/ref/readmobilesensordata.html) | Membaca log yang dipindah manual lewat kabel |
| [Use Git in MATLAB](https://ch.mathworks.com/help/matlab/matlab_prog/use-git-in-matlab.html) | Clone, commit, push dari dalam MATLAB |
| [Set Up Git Source Control](https://ch.mathworks.com/help/simulink/ug/set-up-git-source-control.html) | Mendaftarkan file .mlx dan .mat sebagai biner |
| [System requirements MATLAB untuk Mac, R2025b](https://www.mathworks.com/content/dam/mathworks/mathworks-dot-com/support/sysreq/files/system-requirements-release-2025b-macintosh.pdf) | RAM, ruang penyimpanan, catatan GPU |

### Dataset

| Dataset | Isi | Kapan dipakai |
| --- | --- | --- |
| [UCI HAR](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones) | 30 orang, HP di pinggang, 6 aktivitas, 50 Hz, 10.299 window, 58,2 MB | Dataset utama |
| [UCI HAR versi baru dengan transisi postur](https://archive.ics.uci.edu/dataset/341/smartphone+based+recognition+of+human+activities+and+postural+transitions) | Sinyal mentah utuh tanpa dipotong window, plus label transisi | Kalau ingin meniru persis proses windowing sendiri |
| [HARTH](https://archive.ics.uci.edu/dataset/779/harth) | 22 orang, dua accelerometer di paha dan punggung bawah, 50 Hz, 12 aktivitas, tanpa gyroscope | Pembanding atau variasi multi sensor |

### Paper rujukan

| Paper | Kenapa dibaca |
| --- | --- |
| [Anguita dkk. 2013, A Public Domain Dataset for Human Activity Recognition using Smartphones](https://www.semanticscholar.org/paper/A-Public-Domain-Dataset-for-Human-Activity-using-Anguita-Ghio/83de43bc849ad3d9579ccf540e6fe566ef90a58e) | Paper dataset UCI HAR, wajib disitasi |
| [Logacjov dkk. 2021, HARTH](https://doi.org/10.3390/s21237853) | Membandingkan SVM, KNN, random forest, CNN, dan BiLSTM untuk HAR; SVM terbaik dengan F1 0,81 |
| [Bai dkk. 2018, perbandingan jaringan konvolusi dan rekuren untuk urutan](https://arxiv.org/abs/1803.01271) | Dasar argumen CNN bisa menyamai RNN, dirujuk contoh MathWorks |

### Submission yang sudah diterima, untuk dipelajari

| Repo | Pendekatan | Yang bisa ditiru |
| --- | --- | --- |
| [EdgeHAR](https://github.com/bcap52/EdgeHAR-Efficient-Human-Activity-Recognition-Using-IMU-Sensors) (Juli 2026) | HARTH, window 2,5 detik, fitur mean dan simpangan baku, regresi logistik, akurasi tes sekitar 93,2% | main_script.mlx sekali jalan, rekaman MATLAB Mobile di repo, bagian keterbatasan yang jujur |
| [ActivityRecognition 1DCNN](https://github.com/BHOGALA-SRIKA/ActivityRecognition-1DCNN) (Juli 2026) | UCI HAR 9 kanal, 1D CNN, 91,92% | Tes verify_pipeline dengan PASS atau FAIL, laporan PDF di docs, catatan bantuan AI |
| [Human running Recognition](https://github.com/StavrosKeda/Human-running-Recognition-Using-AI) (Februari 2024) | Data MATLAB Mobile sendiri, spektrogram, GoogLeNet, lari atau tidak | Deteksi langsung dari HP dan video demo |

Posisi rancangan ini: menggabungkan dataset publik, perbandingan ML klasik dan deep learning, serta uji data HP sendiri dalam satu repo, sehingga mencakup kekuatan dari ketiga contoh di atas.
