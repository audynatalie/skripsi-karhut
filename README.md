# Prediksi Hotspot Karhutla Next-Day di Kalimantan dengan GeoMAE

Repositori kode skripsi tentang prediksi keberadaan hotspot satelit pada hari berikutnya (*next-day*) di tingkat sel grid. Metode utamanya adalah **GeoMAE-inspired spatiotemporal masked pretraining** dengan **persistence-gated wind fusion (GeoMAE-ST-PGW)**, ditambah identifikasi hotspot yang tidak biasa (*contextual anomaly*) dengan konteks spasial dan angin.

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
| Metrik utama | PR-AUC pada sel **Emerging-3** (sel tanpa hotspot di t, t−1, t−2), juga PR-AUC keseluruhan dan Recall@K |

Catatan label: sel tanpa deteksi satelit **bukan** bukti tidak ada api. Target adalah *aktivitas hotspot yang teramati satelit*.

### Pembagian waktu

| Bagian | Periode | Peran |
| --- | --- | --- |
| Train | 8 Mei – 31 Jul 2026 | Pretraining dan pelatihan model |
| Development | 1 – 31 Agu 2026 | Pemilihan model, ablasi, analisis anomali |
| Held-out | 1 – 9 Sep 2026 | Sudah pernah dipakai untuk evaluasi, jangan dipakai lagi untuk tuning |

## Metode utama: GeoMAE-ST-PGW

```text
Panel sel-hari (hotspot + cuaca + angin), domain T2 grid 0,25°
   │
   ▼
Masked spatiotemporal pretraining (GeoMAE-inspired)       NB24
   │
   ▼
Fine-tuning next-day t → t+1                               NB30, NB31, NB31B
   │   + konteks spasial tetangga (ST)
   │   + angin yang di-gate oleh sumber persisten
   │     (tetangga aktif ≥ 2 dari 3 hari terakhir)         NB35
   ▼
Skor risiko hotspot t+1 per sel
   │
   ▼
Setelah t+1 teramati: kandidat anomali GeoMAE (NB25)
→ refinement jarak ke sumber persisten ≤ 40 km + angin    NB29D
```

## Struktur repositori

```text
skripsi-karhut/
├── notebooks/
│   ├── 01_data_dan_fitur/               NB01–04
│   ├── 02_eksplorasi_model_awal/        NB05–11
│   ├── 03_koreksi_domain_dan_regional/  NB12–17, NB20
│   ├── 04_anomali_geomae/               NB23–29D
│   ├── 05_geomae_nextday/               NB30–35 (metode utama)
│   └── _arsip/
│       ├── versi_lama/                  versi notebook yang sudah diganti
│       └── baseline_lr_nodegru/         NB18, 19, 19B, 21, 22 (di luar alur utama)
├── config.py              path proyek dan periode data (untuk notebook baru)
├── requirements.txt       paket inti
├── requirements-lock.txt  snapshot pip freeze lama (Sep 2026)
└── README.md

Tidak ada di Git (disimpan lokal):
├── data/                  raw/, intermediate/, processed/, external/
├── model_results/         ekspor CSV, gambar, dan model dari tiap notebook
└── src/karhut/            modul spatial, wind, evaluation
```

## Daftar notebook

Kolom **Status**: ✅ selesai, ⭐ hasil utama, ⚠️ ada catatan.

### 01 — Data dan fitur

| NB | Isi | Status |
| --- | --- | --- |
| 01 | Audit dataset FIRMS mentah | ⚠️ ada file harian kosong, lihat catatan data |
| 02 | Proof of concept data hotspot Kalimantan & Sumatera | ✅ |
| 03 | Spatial binning ke grid, panel sel-hari | ✅ |
| 04 | Feature engineering (lag, rolling, cuaca) | ✅ |

### 02 — Eksplorasi model awal (domain Kalimantan sebelum koreksi)

| NB | Isi | Status |
| --- | --- | --- |
| 05 | RF, Gradient Boosting, XGBoost dan ablasi fitur | ✅ |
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
| 15 | Graph temporal: GCN-GRU, GAT-GRU | ✅ |
| 16 v2 | Pemilihan region zoom dan hidrografi | ✅ |
| 17 v2 | Kunci region dari data train saja, dataset grid 0,25° | ✅ |
| 20 | Model graph pembanding di domain T2: NodeMLP, GCN, GAT, GCN-GRU, GAT-GRU | ✅ |

### 04 — Anomali hotspot GeoMAE-inspired

| NB | Isi | Status |
| --- | --- | --- |
| 23 | Formulasi masalah anomali hotspot | ✅ |
| 23B, 23C | Dekomposisi dan refinement konteks lingkungan | ✅ |
| 23D, 23D1, 23D2 | Data eksternal dan Dynamic World (tidak lolos gate cakupan) | ✅ |
| 24 | **GeoMAE-inspired masked pretraining** | ⭐ |
| 24B, 24C | Validasi dan robustness GeoMAE | ✅ |
| 25 | Skoring anomali final (kandidat robust) | ⭐ |
| 26, 27, 28 | Hasil, studi kasus, bootstrap, peta anomali | ✅ |
| 29, 29B, 29C | Iterasi refinement spasial + angin | ✅ iterasi |
| 29D | Refinement *distance-first*: sumber persisten ≤ 40 km | ⭐ ⚠️ |

### 05 — GeoMAE untuk prediksi next-day (metode utama)

| NB | Isi | Status |
| --- | --- | --- |
| 30 | Linear probe GeoMAE next-day | ⚠️ |
| 31 | GeoMAE-ST-Wind fine-tuned | ⚠️ |
| 31B | Ablasi terkontrol GeoMAE-T / ST / ST-Wind / Transformer scratch | ⭐ ⚠️ |
| 32 | Diagnostik GeoMAE, analisis error spasial/angin | ✅ |
| 33 | Laporan sintesis untuk pembimbing | ✅ |
| 34 | Ablasi keluarga GeoMAE dan diagnostik arah angin | ✅ |
| 35 | **GeoMAE-ST-PGW: fusi angin dengan persistence gate** | ⭐ terbaru |

⚠️ NB29D, 30, 31, 31B: sel terakhir (ekspor/ringkasan) berhenti karena **kernel VS Code crash**, kemungkinan kehabisan memori, bukan karena bug kode. Hasil di sel sebelumnya tetap valid. Untuk melengkapinya, restart kernel lalu jalankan ulang notebook tersebut.

Beberapa notebook GeoMAE (NB30–35) masih memuat skor baseline lama sebagai referensi di tabel outputnya. Isinya tidak diubah agar kode dan output tersimpan tetap konsisten.

## Hasil GeoMAE dan pembanding (development Agustus, domain T2)

PR-AUC pada baris sel-hari Agustus yang sama (Emerging-3: 1.241 baris, 224 positif). Model ber-seed dilaporkan sebagai rata-rata/ensemble 3 seed.

| Model | Sumber | Emerging-3 | Keseluruhan |
| --- | --- | --- | --- |
| **GeoMAE-ST-PGW** | NB35 | **0,330** | 0,799 |
| GeoMAE-ST | NB31B | 0,322 | 0,823 |
| GAT | NB20 | 0,307 | 0,824 |
| GeoMAE-T (tanpa spasial) | NB31B | 0,289 | 0,836 |
| GeoMAE-ST-Wind (angin mentah) | NB31B | 0,286 | 0,767 |
| NodeMLP | NB20 | 0,281 | 0,879 |
| GAT-GRU-L7 | NB20 | 0,263 | 0,679 |
| Transformer-ST-Wind tanpa pretraining | NB31B | 0,253 | 0,823 |
| GCN-GRU-L7 | NB20 | 0,228 | 0,743 |
| GCN | NB20 | 0,214 | 0,779 |
| Persistence (hotspot t → t+1) | NB18 | 0,181 | 0,715 |

Ablasi di NB35 (bootstrap date-block 95%):
- Persistence-gated wind vs angin mentah: Emerging +0,045 (CI 0,014 sampai 0,076), **positif jelas**.
- Persistence-gated wind vs tanpa angin: Emerging +0,010 (CI −0,006 sampai 0,023), belum signifikan.
- Pretraining (GeoMAE-ST-Wind vs Transformer scratch, NB31B/NB32): Emerging +0,033.

Catatan: Agustus adalah data development yang dipakai berulang, bukan uji independen. GeoMAE-ST-PGW belum dievaluasi di September.

## Refinement anomali (NB29D, Agustus)

620 kandidat anomali robust → 118 Emerging → 96 dekat sumber persisten (≤ 40 km) dan **22 terisolasi** (prioritas lebih tinggi). Ini prioritas investigasi, bukan pembakaran yang terverifikasi.

## Catatan data

NB01 mencatat beberapa file FIRMS harian kosong (Kalimantan: 1 Jun, 11–16 Jul, 3 Agu 2026; Sumatera di sebagian besar tanggal yang sama). Kemungkinan besar unduhannya gagal, tetapi di panel tanggal tersebut terhitung sebagai tidak ada hotspot. Perlu diunduh ulang dari arsip FIRMS atau ditandai sebagai tanggal tidak valid sebelum hasil difinalkan.

## Cara menjalankan

1. Clone repo dan buat environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   pip install -r requirements.txt
   ```
2. Letakkan folder `data/` dan `src/karhut/` di root proyek (tidak ikut di Git).
3. Buka notebook di VS Code/Jupyter dan jalankan berurutan per tahap. Setiap notebook mencari root proyek otomatis, jadi bisa dijalankan dari folder tahapnya.
4. Hasil tersimpan di `model_results/<nama_eksperimen>/`. Notebook tahap berikutnya membaca ekspor dari tahap sebelumnya.

Untuk notebook baru, gunakan `config.py` agar path dan periode data konsisten (contoh pemakaian ada di docstring-nya).
