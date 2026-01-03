# Tugas 0/1 Knapsack — Backtracking & Dynamic Programming (Python)

Repository ini berisi implementasi **0/1 Knapsack Problem** menggunakan **Dynamic Programming (DP)**,
disertai analisis **Backtracking (pruning)** sebagai pembanding efisiensi terhadap **Brute Force**.
Laporan lengkap tersedia di **`report.pdf`**.

---

## 📌 Ringkasan Kasus
- **Jumlah item**: 10 item langka
- **Kapasitas maksimum**: **W = 55 kg**
- **Brute Force (teoritis)**: **2¹⁰ = 1024** kombinasi
- **Backtracking**: melakukan **pruning** → simpul dievaluasi jauh lebih sedikit (pada laporan: **~240**)

---

## 📦 Tabel Data Item (10 Item)
| No | Nama Item | Berat (kg) | Nilai |
|---:|-----------|-----------:|------:|
| 1 | Portable DNA Sequencer Mini | 9 | 48 |
| 2 | Thermal Drone Sensor Module | 7 | 42 |
| 3 | LiDAR Mapping Unit Compact | 14 | 65 |
| 4 | Quantum Random Number Generator | 6 | 38 |
| 5 | Underwater Acoustic Recorder | 11 | 52 |
| 6 | Hyperspectral Camera Core | 18 | 75 |
| 7 | Soil Microbiome Analyzer | 10 | 50 |
| 8 | Atmospheric Gas Sampler Nano | 5 | 30 |
| 9 | Wildlife GPS Collar Prototype | 8 | 45 |
| 10 | Edge-AI Inference Accelerator | 12 | 60 |

File data juga disediakan dalam format CSV: **`data_items.csv`**.

---

## 📊 Perbandingan Berdasarkan Data Eksekusi
| Aspek | Brute Force | Backtracking |
|------|------------|--------------|
| Jumlah item | 10 item | 10 item |
| Jumlah kombinasi teoritis | 1024 | < 1024 |
| Kapasitas maksimum | 55 kg | 55 kg |
| Solusi optimal | Ya | Ya |
| Nilai maksimum | Sama (optimal) | Sama (optimal) |
| Total berat solusi | ≤ 55 kg | ≤ 55 kg |
| Cabang tidak valid | Tetap dievaluasi | Dipangkas (pruning) |
| Jumlah simpul dievaluasi | 1024 | 240 |
| Efisiensi pencarian | Rendah | Tinggi |

File data perbandingan juga disediakan: **`perbandingan_data.csv`**.

---

## 📈 Grafik & Diagram (Keren + Siap Laporan)
### 1) Grafik Perbandingan Simpul (Bar Horizontal)
![Grafik Perbandingan Simpul](screenshots/grafik_perbandingan_bruteforce_vs_backtracking.png)

### 2) Grafik Indikator (Semua Indikator)
![Grafik Indikator](screenshots/grafik_indikator_semua_perbandingan.png)

### 3) Diagram Radar (Berdasarkan Data Eksekusi)
![Diagram Radar Eksekusi](screenshots/diagram_radar_berdasarkan_data_eksekusi.png)

---

## ▶️ Cara Menjalankan (macOS / Linux)
> Jika Python dari Homebrew dan muncul **externally-managed-environment**, gunakan venv.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/knapsack_dp.py
```

Output program menampilkan:
1) Nilai maksimum  
2) Total berat terpilih  
3) Daftar item terpilih  

---

## 🧩 Struktur Repository
```
.
├── report.pdf
├── src/
│   └── knapsack_dp.py
├── screenshots/
│   ├── grafik_perbandingan_bruteforce_vs_backtracking.png
│   ├── grafik_indikator_semua_perbandingan.png
│   ├── diagram_radar_berdasarkan_data_eksekusi.png
│   └── diagram_radar_perbandingan_knapsack.png
├── data_items.csv
├── perbandingan_data.csv
├── requirements.txt
└── .gitignore
```

---

## 👤 Identitas
- **Nama**: Muh. Alhaikal  
- **NIM**: 105841118623  
- **Kelas**: 5F  
- **Mata Kuliah**: Grafik Komputer  
- **Tahun**: 2026
