# Real-Time Object Detection with YOLOv8

Aplikasi deteksi objek real-time menggunakan YOLOv8 dengan antarmuka berbasis OpenCV. Aplikasi ini dapat mendeteksi berbagai objek dari webcam dan menampilkan hasil deteksi secara langsung dengan statistik real-time.

## Fitur Utama

- Deteksi objek real-time dari webcam
- Menampilkan FPS dan statistik deteksi
- Filter deteksi berdasarkan kelas objek target
- Threshold kepercayaan yang dapat dikonfigurasi
- Simpan screenshot hasil deteksi
- Reset statistik on-the-fly
- Dukungan multiple camera indices

## Persyaratan Sistem

- **OS**: Windows, Linux, atau macOS
- **Python**: 3.8 atau lebih tinggi
- **Webcam**: Terintegrasi atau USB
- **RAM**: Minimal 4GB (8GB direkomendasikan)
- **GPU**: Opsional (CPU juga support, tapi lebih lambat)

## Instalasi

### 1. Clone atau Download Project


### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Atau jika menggunakan conda:

```bash
conda install -c conda-forge ultralytics opencv
```

### 3. Download Model YOLOv8

Model `yolov8n.pt` sudah disediakan di folder project. Jika belum ada, Anda dapat mendownloadnya otomatis saat menjalankan aplikasi pertama kali.

## Penggunaan

### Menjalankan Deteksi Object

```bash
python app.py
```

### Mengecek Indeks Kamera

Jika Anda memiliki multiple camera atau ingin memastikan camera index yang benar:

```bash
python cek_kamera.py
```

Output contoh:
```
Kamera tersedia di index 0
Kamera tersedia di index 1
```

## Kontrol Aplikasi

Saat aplikasi berjalan, gunakan tombol keyboard berikut:

| Tombol | Fungsi |
|--------|--------|
| **Q** | Menutup aplikasi |
| **S** | Simpan screenshot hasil deteksi |
| **R** | Reset statistik deteksi |

## Konfigurasi

Edit file [app.py](app.py) di bagian `# KONFIGURASI APLIKASI` untuk mengubah pengaturan:

```python
MODEL_PATH = "yolov8n.pt"           # Path ke model YOLOv8
CAMERA_INDEX = 0                     # Index kamera (0 = default, 1, 2, dll)
CONFIDENCE_THRESHOLD = 0.5           # Minimum confidence (0.0 - 1.0)
FRAME_WIDTH = 1280                   # Lebar frame
FRAME_HEIGHT = 720                   # Tinggi frame
```

### Target Classes (Objek yang Akan Dideteksi)

Ubah list `TARGET_CLASSES` untuk mengubah objek yang ingin dideteksi:

```python
TARGET_CLASSES = [
    "person", "bottle", "glass", "phone", "backpack", 
    "hat", "book", "laptop", "keyboard", "mouse", 
    "smartphone", "ballpoint"
]
```

## Output dan Hasil

### Informasi Real-Time (Pojok Kiri Atas)
- **FPS**: Frame per second
- **Frame**: Jumlah frame yang diproses
- **Objects**: Jumlah objek terdeteksi di frame saat ini
- **Confidence**: Threshold kepercayaan yang digunakan
- **Camera**: Indeks kamera yang digunakan

### Statistik Deteksi (Pojok Kiri Bawah)
Menampilkan jumlah total setiap jenis objek yang terdeteksi, diurutkan dari yang paling banyak.

### Screenshot
Screenshot disimpan dengan format: `screenshot_[timestamp].jpg`

## Troubleshooting

### "Failed to open camera at index 0"

**Solusi:**
1. Jalankan `python cek_kamera.py` untuk cari indeks kamera yang benar
2. Ubah `CAMERA_INDEX` di [app.py](app.py) sesuai hasil
3. Pastikan aplikasi lain tidak menggunakan kamera

### "Error loading model"

**Solusi:**
1. Pastikan file `yolov8n.pt` ada di folder project
2. Download model: 
   ```python
   from ultralytics import YOLO
   model = YOLO("yolov8n.pt")  # Auto-download jika tidak ada
   ```

### FPS Rendah / Lag

**Solusi:**
1. Gunakan model lebih kecil: `yolov8n.pt` (nano) atau `yolov8s.pt` (small)
2. Kurangi resolusi: `FRAME_WIDTH` dan `FRAME_HEIGHT`
3. Naikkan `CONFIDENCE_THRESHOLD` untuk filter false positives
4. Gunakan GPU jika tersedia

### Deteksi Tidak Akurat

**Solusi:**
1. Turunkan `CONFIDENCE_THRESHOLD` (mis: 0.3 atau 0.4)
2. Pastikan pencahayaan cukup baik
3. Gunakan model yang lebih besar: `yolov8m.pt` atau `yolov8l.pt`

## Model YOLOv8 yang Tersedia

| Model | Size | Speed | Accuracy | Parameter |
|-------|------|-------|----------|-----------|
| YOLOv8n | Nano | Sangat Cepat | Akurat | Paling ringan |
| YOLOv8s | Small | Cepat | Lebih Akurat | Rekomendasi |
| YOLOv8m | Medium | Normal | Akurat | Akurat |
| YOLOv8l | Large | Lambat | Sangat Akurat | Paling akurat |

Ubah `MODEL_PATH` ke model pilihan Anda.

## Struktur Project

```
yolo_project/
├── app.py                    # Aplikasi utama
├── cek_kamera.py            # Script cek indeks kamera
├── yolov8n.pt              # Model YOLOv8 Nano (pre-trained)
├── requirements.txt         # Dependencies
└── README.md               # Dokumentasi ini
```

## Contoh Use Case

### 1. Deteksi Orang di Ruangan
```python
TARGET_CLASSES = ["person"]
CONFIDENCE_THRESHOLD = 0.6
```

### 2. Deteksi Objek di Meja Kerja
```python
TARGET_CLASSES = ["laptop", "keyboard", "mouse", "phone", "book"]
CONFIDENCE_THRESHOLD = 0.5
```

### 3. Deteksi Safety (helm, rompi, dll)
Gunakan YOLOv8 dengan custom training dataset untuk objek khusus.

## Performance Tips

1. **Gunakan GPU**: Instal CUDA dan PyTorch untuk GPU
   ```bash
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
   ```

2. **Kurangi Resolusi Frame**: Lebih cepat tapi kurang akurat
   ```python
   FRAME_WIDTH = 640
   FRAME_HEIGHT = 480
   ```

3. **Naikkan Confidence Threshold**: Mengurangi false positives
   ```python
   CONFIDENCE_THRESHOLD = 0.6  # atau lebih tinggi
   ```

4. **Gunakan Model Nano/Small**: Lebih cepat, cocok untuk real-time
   ```python
   MODEL_PATH = "yolov8n.pt"  # Nano (paling cepat)
   ```

## Lisensi

YOLOv8 dilisensikan di bawah AGPL-3.0.

## Referensi

- [Ultralytics YOLOv8 Documentation](https://docs.ultralytics.com/)
- [OpenCV Documentation](https://docs.opencv.org/)
- [YOLO Guide](https://www.ultralytics.com/yolo)

---

Dibuat menggunakan YOLOv8 dan OpenCV
