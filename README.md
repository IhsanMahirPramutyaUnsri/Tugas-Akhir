# ♟️ Chess Tournament Management System

Sistem Manajemen Turnamen Catur dengan ELO Rating System

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-complete-success.svg)

---

## 📋 Deskripsi

Aplikasi desktop untuk mengelola turnamen catur dengan fitur:
- ✅ Manajemen Pemain (CRUD)
- ✅ Pemain Regular & Pemain Bertitel (GM, IM, FM, dll)
- ✅ Input Hasil Pertandingan
- ✅ Auto-calculate ELO Rating
- ✅ Klasemen Real-time
- ✅ Statistik Turnamen
- ✅ Riwayat Pertandingan (Stack)
- ✅ Save/Load Data (JSON)

---

## 🎓 Tugas Akhir Praktikum Progdas 2025

### Modul yang Diimplementasikan:

| Modul | Topik | Implementasi | Status |
|-------|-------|--------------|--------|
| 1 | Variabel, Tipe Data, Array | `models/player.py` | ✅ |
| 2 | Pengkondisian (if, elif, else) | `utils/validator.py` | ✅ |
| 3 | Perulangan (for, while) | `utils/calculator.py` | ✅ |
| 4 | Function/Method | `utils/calculator.py` | ✅ |
| 5 | Class, Constructor, Inheritance | `models/titled_player.py` | ✅ |
| 6 | Polymorphism, Abstraction, Encapsulation | `models/participant.py` | ✅ |
| 7 | Stack & Queue | `utils/data_manager.py` | ✅ |
| 8 | GUI (Tkinter) | `gui/main_window.py` | ✅ |

---

## 📁 Struktur Project

```
TA_PROGDAS_NAMA_NIM_CHESS_TOURNAMENT/
│
├── main.py                          # Entry point (jalankan dari sini)
│
├── models/                          # Class models (Modul 5 & 6)
│   ├── __init__.py
│   ├── player.py                    # Class Player
│   ├── titled_player.py             # Inheritance dari Player
│   ├── match.py                     # Class Match
│   └── participant.py               # Abstract Class
│
├── utils/                           # Utility functions (Modul 4)
│   ├── __init__.py
│   ├── calculator.py                # Function hitung ELO, poin
│   ├── data_manager.py              # Stack & Queue (Modul 7)
│   ├── validator.py                 # Validasi input (Modul 2)
│   └── file_handler.py              # Save/Load JSON
│
├── gui/                             # GUI components (Modul 8)
│   ├── __init__.py
│   └── main_window.py               # Main GUI window
│
├── data/                            # Data storage
│   └── tournament_data.json         # Auto-generated
│
├── requirements.txt                 # Dependencies
└── README.md                        # Dokumentasi (file ini)
```

---

## 🚀 Cara Install & Menjalankan

### 1. **Persiapan**

Pastikan Python 3.8+ sudah terinstall:
```bash
python --version
```

### 2. **Download/Clone Project**

Download semua file dan letakkan sesuai struktur folder di atas.

### 3. **Install Dependencies (Optional)**

```bash
pip install -r requirements.txt
```

**Note:** Tkinter biasanya sudah included dengan Python. Jika belum:
- **Ubuntu/Debian:** `sudo apt-get install python3-tk`
- **Windows/Mac:** Sudah included

### 4. **Jalankan Aplikasi**

```bash
python main.py
```

atau di Windows:
```bash
python main.py
```

---

## 🎮 Cara Menggunakan

### 1. **Tambah Pemain**
   - Klik tombol "➕ Tambah Pemain"
   - Isi nama dan rating (default: 1500)
   - Klik "Simpan"

### 2. **Tambah Pemain Bertitel** (GM, IM, FM, dll)
   - Klik "⭐ Tambah Pemain Bertitel"
   - Pilih gelar (GM, IM, FM, dll)
   - Klik "Simpan"

### 3. **Input Hasil Pertandingan**
   - Klik "⚔️ Input Hasil Pertandingan"
   - Pilih pemain White dan Black
   - Pilih hasil (White Win / Black Win / Draw)
   - Klik "Simpan"
   - **Rating akan otomatis terupdate!**

### 4. **Lihat Klasemen**
   - Klasemen otomatis terupdate di tabel kanan
   - Sort berdasarkan: Poin → Rating
   - Posisi 1-3 diberi warna Gold, Silver, Bronze

### 5. **Lihat Statistik**
   - Klik "📈 Lihat Statistik"
   - Lihat: Total pemain, pertandingan, rating rata-rata, dll

### 6. **Riwayat Pertandingan**
   - Klik "📜 Riwayat Pertandingan"
   - Lihat semua pertandingan yang sudah dimainkan
   - **Undo** pertandingan terakhir jika salah input

### 7. **Simpan Data**
   - Klik "💾 Simpan Data"
   - Data tersimpan di `data/tournament_data.json`

### 8. **Load Data**
   - Data otomatis di-load saat aplikasi dibuka
   - Jika file `tournament_data.json` ada

---

## 📊 Screenshot

### Main Window
```
┌─────────────────────────────────────────────────────────────┐
│          ♟️ CHESS TOURNAMENT MANAGER ♟️                     │
│     Sistem Manajemen Turnamen Catur dengan ELO Rating       │
├───────────────────┬─────────────────────────────────────────┤
│                   │        🏆 KLASEMEN TURNAMEN             │
│ 📊 Info Turnamen  │                                         │
│ 👥 Total: 8       │ Pos | Nama | Rating | Poin | W/D/L    │
│ ⚔️ Pertandingan:12│ ─────────────────────────────────────  │
│                   │  1  | GM Ahmad | 2150 | 7.5 | 7/1/1   │
│ ➕ Tambah Pemain  │  2  | Budi     | 2100 | 7.0 | 6/2/1   │
│ ⭐ Tambah Bertitel│  3  | Citra    | 2080 | 6.5 | 6/1/2   │
│ ⚔️ Input Hasil    │ ...                                     │
│ 📈 Statistik      │                                         │
│ 📜 Riwayat        │                                         │
│ 🗑️ Hapus Pemain   │                                         │
│                   │                                         │
│ 💾 Simpan Data    │                                         │
│ ❌ Keluar         │                                         │
└───────────────────┴─────────────────────────────────────────┘
```

---

## 🔧 Fitur Detail

### ⚡ ELO Rating System

Menggunakan formula FIDE standar:
```
Expected Score = 1 / (1 + 10^((Rating_B - Rating_A) / 400))
New Rating = Old Rating + K × (Actual - Expected)
```

**K-factor:** 32 (standar untuk turnamen reguler)

### 📚 Data Structures

1. **Stack (LIFO)** - Untuk history pertandingan
   - Push: Tambah pertandingan baru
   - Pop: Undo pertandingan terakhir
   - Peek: Lihat terakhir tanpa hapus

2. **Queue (FIFO)** - Untuk pairing pertandingan (future feature)
   - Enqueue: Tambah ke antrian
   - Dequeue: Ambil dari depan
   - Peek: Lihat depan tanpa hapus

### 💾 Save Format (JSON)

```json
{
  "tournament_name": "Chess Tournament 2025",
  "total_players": 8,
  "total_matches": 12,
  "players": [
    {
      "name": "Ahmad",
      "rating": 1850.5,
      "points": 7.5,
      "wins": 7,
      "draws": 1,
      "losses": 1
    }
  ],
  "matches": [...]
}
```

---

## 🐛 Troubleshooting

### Problem: Tkinter tidak ditemukan
**Solution:**
- Ubuntu: `sudo apt-get install python3-tk`
- Fedora: `sudo dnf install python3-tkinter`

### Problem: Import error
**Solution:**
- Pastikan struktur folder sesuai
- Pastikan semua file `__init__.py` ada

### Problem: Data tidak tersimpan
**Solution:**
- Check permission folder `data/`
- Pastikan folder `data/` ada (auto-created)

---

## 📝 Testing Checklist

- [ ] Tambah pemain regular
- [ ] Tambah pemain bertitel (GM, IM, dll)
- [ ] Input hasil pertandingan
- [ ] Check klasemen terupdate
- [ ] Check rating berubah setelah pertandingan
- [ ] Lihat statistik turnamen
- [ ] Lihat riwayat pertandingan
- [ ] Undo pertandingan terakhir (Stack)
- [ ] Hapus pemain
- [ ] Simpan data
- [ ] Load data (restart app)
- [ ] Search pemain
- [ ] Double-click pemain (detail)

---

## 🚀 Future Improvements (Optional)

- [ ] Export klasemen ke PDF
- [ ] Grafik statistik (matplotlib)
- [ ] Swiss pairing system otomatis
- [ ] Tie-break system (Buchholz, Sonneborn-Berger)
- [ ] Print certificate untuk pemenang
- [ ] Dark mode toggle
- [ ] Multi-language support
- [ ] Database integration (SQLite)

---

