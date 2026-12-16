# Prediksi Hotspot Kebakaran Hutan dan Lahan (Karhutla) Next-Day di Kalimantan

Repositori kode skripsi tentang prediksi keberadaan hotspot satelit pada hari berikutnya (*next-day*) di tingkat sel grid, dilanjutkan dengan identifikasi hotspot yang tidak biasa (*contextual anomaly*) memakai model GeoMAE-inspired dan konteks spasial + angin.

**Penulis:** Audy Natalie Cecilia Rumahorbo, Teknik Komputer, Universitas Indonesia

> Status: riset aktif menjelang seminar proposal. Notebook disimpan beserta outputnya sebagai jejak eksperimen.

## Ringkasan riset

| Aspek | Keterangan |
| --- | --- |
| Data hotspot | NASA FIRMS VIIRS, diagregasi per sel grid per hari |
| Data cuaca | Cuaca per jam (suhu, RH, presipitasi, BLH, VPD, angin) diagregasi harian |
| Wilayah | Kalimantan, domain regional **T2** dengan grid **0,25°** (133 sel) |
| Periode | Mei–September 2026 |
| Target | Ada/tidaknya hotspot terdeteksi satelit di sel pada hari *t+1* |
| Metrik utama | PR-AUC (data sangat tidak seimbang), juga Recall@K |

Catatan label: sel tanpa deteksi satelit **bukan** bukti tidak ada api. Target adalah *aktivitas hotspot yang teramati satelit*.

### Pembagian waktu

| Bagian | Periode | Peran |
| --- | --- | --- |
| Train | 8 Mei – 31 Jul 2026 | Pelatihan model |
| Development | 1 – 31 Agu 2026 | Pemilihan model, ablasi, analisis anomali |
| Held-out | 1 – 9 Sep 2026 | Backtest final (NB21). **Sudah dipakai, jangan dipakai lagi untuk tuning.** |

## Alur riset

```text
Data FIRMS + cuaca
   │
   ▼
01 Audit data, binning grid, fitur lag/rolling
   │
   ▼
02 Eksplorasi model awal: LR, RF, XGBoost, LightGBM, CatBoost, LSTM, ConvLSTM, FWI
   │
   ▼
03 Koreksi domain spasial (darat/laut), kunci region T2 dari data train,
   dataset grid 0,25°, ablasi spasial + angin, model graph temporal
   │
   ▼
04 Backtest final September: LR13 vs NodeGRU-L14            ← baseline prediksi
   │
   ▼
05 Anomali hotspot: GeoMAE-inspired masked pretraining → kandidat anomali robust
   → refinement jarak ke sumber persisten (40 km) + angin   ← NB29D
   │
   ▼
06 GeoMAE untuk prediksi next-day, ablasi spasial/angin,
   laporan sintesis untuk pembimbing (NB33)
```

## Struktur repositori

```text
skripsi-karhut/
├── notebooks/
│   ├── 01_data_dan_fitur/               NB01–04
│   ├── 02_eksplorasi_model_awal/        NB05–11
│   ├── 03_koreksi_domain_dan_regional/  NB12–20
│   ├── 04_backtest_final_september/     NB21–22
│   ├── 05_anomali_geomae/               NB23–29D
│   ├── 06_geomae_nextday/               NB30–35
│   └── _arsip/                          versi lama yang sudah diganti
├── config.py              path proyek dan periode data (untuk notebook baru)
├── requirements.txt       paket inti
├── requirements-lock.txt  snapshot pip freeze lama (Sep 2026)
└── README.md

Tidak ada di Git (disimpan lokal):
├── data/                  raw/, intermediate/, processed/, external/
├── model_results/         ekspor CSV, gambar, dan model dari tiap notebook
└── src/karhut/            modul spatial, wind, evaluation (dipakai NB19–21)
```

## Daftar notebook

Kolom **Status**: ✅ selesai, ⭐ hasil utama untuk sempro, ⚠️ ada catatan.

### 01 — Data dan fitur

| NB | Isi | Status |
| --- | --- | --- |
| 01 | Audit dataset FIRMS mentah | ✅ |
| 02 | Proof of concept data hotspot Kalimantan & Sumatera | ✅ |
| 03 | Spatial binning ke grid, panel sel-hari | ✅ |
| 04 | Feature engineering (lag, rolling, cuaca) | ✅ |

### 02 — Eksplorasi model awal

| NB | Isi | Status |
| --- | --- | --- |
| 05 | Baseline LR, RF, GB, XGBoost dan ablasi fitur | ✅ |
| 06 | Fitur spatial lag (tetangga) | ✅ |
| 07 | LightGBM dan CatBoost | ✅ |
| 08 | LSTM | ✅ |
| 09 | ConvLSTM | ✅ |
| 10 | Fitur Fire Weather Index (FWI) | ✅ |
| 11 | Analisis hotspot baru (*emerging*) | ✅ |

### 03 — Koreksi domain dan regional

| NB | Isi | Status |
| --- | --- | --- |
| 12 | Zoom spasial dan analisis darat/air | ✅ |
| 12b v2 | Koreksi domain spasial Kalimantan | ✅ |
| 12c | Rebuild baseline setelah koreksi | ✅ |
| 13 | Arah angin dan keselarasan tetangga | ✅ |
| 14 | Graph statis dan GAT | ✅ |
| 15 | Graph temporal: Node-GRU, GCN-GRU, GAT-GRU | ✅ |
| 16 v2 | Pemilihan region zoom dan hidrografi | ✅ |
| 17 v2 | Kunci region dari data train saja, dataset grid 0,25° | ✅ |
| 18 | Baseline model regional | ✅ |
| 19, 19B | Eksperimen dan ablasi spasial + angin | ✅ |
| 20 | Graph lokal + temporal (NodeGRU) | ✅ |

### 04 — Backtest final September

| NB | Isi | Status |
| --- | --- | --- |
| 21 | Rolling backtest September: LR13 vs NodeGRU-L14 | ⭐ |
| 22 | Overlay prediksi vs titik FIRMS aktual | ✅ |

### 05 — Anomali hotspot GeoMAE-inspired

| NB | Isi | Status |
| --- | --- | --- |
| 23 | Formulasi masalah anomali hotspot | ✅ |
| 23B, 23C | Dekomposisi dan refinement konteks lingkungan | ✅ |
| 23D, 23D1, 23D2 | Data eksternal dan Dynamic World (tidak lolos gate cakupan) | ✅ |
| 24, 24B, 24C | GeoMAE-inspired masked pretraining, validasi, robustness | ✅ |
| 25 | Skoring anomali final (kandidat robust) | ⭐ |
| 26, 27, 28 | Hasil, studi kasus, bootstrap, peta anomali | ✅ |
| 29, 29B, 29C | Iterasi refinement spasial + angin | ✅ iterasi |
| 29D | Refinement *distance-first*: sumber persisten ≤ 40 km | ⭐ ⚠️ |

### 06 — GeoMAE untuk prediksi next-day

| NB | Isi | Status |
| --- | --- | --- |
| 30 | Linear probe GeoMAE next-day | ⚠️ |
| 31 | GeoMAE-ST-Wind fine-tuned (juga dievaluasi di September) | ⚠️ |
| 31B | Ablasi terkontrol GeoMAE / spasial / angin | ⚠️ |
| 32 | Diagnostik GeoMAE vs NodeGRU, analisis error spasial/angin | ✅ |
| 33 | **Laporan sintesis untuk pembimbing** | ⭐ |
| 34 | Ablasi keluarga GeoMAE dan diagnostik arah angin | ✅ |
| 35 | Fusi angin dengan *persistence gate* | ✅ terbaru |

⚠️ NB29D, 30, 31, 31B: sel terakhir (ekspor/ringkasan) berhenti karena **kernel VS Code crash**, kemungkinan kehabisan memori, bukan karena bug kode. Hasil di sel sebelumnya tetap valid. Untuk melengkapinya, restart kernel lalu jalankan ulang notebook tersebut.

### Arsip

`notebooks/_arsip/` berisi versi yang sudah digantikan: NB12b v1, NB16 v1 (tidak selesai), dan NB17 v1 (berhenti di join cuaca). Disimpan hanya untuk jejak, tidak perlu dijalankan.

## Ringkasan hasil (dari NB33)

Prediksi next-day, development Agustus, PR-AUC pada sel **Emerging-3** (tanpa hotspot di t, t−1, t−2):

| Model | Emerging-3 | Keseluruhan |
| --- | --- | --- |
| NodeGRU-L14 | 0,337 | 0,867 |
| GeoMAE-ST | 0,322 | 0,823 |
| GeoMAE-T | 0,289 | 0,836 |
| GeoMAE-ST-Wind | 0,286 | 0,767 |
| LR13 | 0,277 | 0,878 |

Held-out September (NB21, NB31): NodeGRU-L14 0,327; LR13 0,290; GeoMAE-ST-Wind fine-tuned 0,263 (Emerging-3).

Refinement anomali (NB29D, Agustus): 620 kandidat anomali robust → 118 Emerging → 96 dekat sumber persisten (≤ 40 km) dan **22 terisolasi** (prioritas lebih tinggi). Ini prioritas investigasi, bukan pembakaran yang terverifikasi.

## Cara menjalankan

1. Clone repo dan buat environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   pip install -r requirements.txt
   ```
2. Letakkan folder `data/` dan `src/karhut/` di root proyek (tidak ikut di Git).
3. Buka notebook di VS Code/Jupyter dan jalankan berurutan per tahap. Setiap notebook mencari root proyek otomatis (folder yang berisi `data/`), jadi bisa dijalankan dari folder tahapnya.
4. Hasil tersimpan di `model_results/<nama_eksperimen>/`. Notebook tahap berikutnya membaca ekspor dari tahap sebelumnya.

Untuk notebook baru, gunakan `config.py` agar path dan periode data konsisten (contoh pemakaian ada di docstring-nya).
