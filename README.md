<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:4C1D95,100:A855F7&height=220&section=header&text=Belajar%20OpenCV&fontSize=55&fontColor=ffffff&animation=fadeIn&desc=Computer%20Vision%20dengan%20Python&descSize=18&fontAlignY=35&descAlignY=58" width="100%" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=20&pause=1000&color=A855F7&center=true&vCenter=true&width=600&lines=Dari+baca+gambar...;...sampai+deteksi+wajah+%F0%9F%91%80;...dan+klasifikasi+gambar+%F0%9F%A4%96" />

<br/><br/>

<img src="https://img.shields.io/badge/Python-7C3AED?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/OpenCV-7C3AED?style=for-the-badge&logo=opencv&logoColor=white" />
<img src="https://img.shields.io/badge/MediaPipe-7C3AED?style=for-the-badge&logo=mediapipe&logoColor=white" />
<img src="https://img.shields.io/badge/scikit--learn-7C3AED?style=for-the-badge&logo=scikitlearn&logoColor=white" />
<img src="https://img.shields.io/badge/NumPy-7C3AED?style=for-the-badge&logo=numpy&logoColor=white" />

</div>

## ✨ Galeri Hasil

<table>
<tr><th width="50%">🖊️ Deteksi Tepi</th><th width="50%">🐦 Deteksi Kontur</th></tr>
<tr><td><img src="dokumentasi/09_edge.png" width="100%" /></td><td><img src="dokumentasi/11_contour.png" width="100%" /></td></tr>
<tr><th width="50%">🎯 Deteksi Warna</th><th width="50%">🕶️ Face Anonymizer</th></tr>
<tr><td><img src="dokumentasi/13_deteksi_warna_wajah_blur.png" width="100%" /></td><td><img src="dokumentasi/15_face_blur.png" width="100%" /></td></tr>
</table>

## 🧰 Library yang Digunakan

| Library | Perannya di repo ini | Dipakai untuk |
|---|---|---|
| 👁️ **OpenCV** (`cv2`) | Mesin utama pengolahan citra | Membaca gambar, video, dan webcam, crop, konversi warna, blur, threshold, deteksi tepi dan kontur, menggambar |
| 🔢 **NumPy** | Pengolah array, karena gambar pada dasarnya kumpulan angka | Operasi piksel, batas rentang warna, menyiapkan data model |
| 🙂 **MediaPipe** | Model siap pakai dari Google | Mendeteksi wajah untuk disamarkan, dan mengambil 468 titik wajah (Face Landmarker) untuk deteksi emosi |
| 🔤 **EasyOCR** | Pembaca teks (OCR) | Menemukan dan membaca tulisan di dalam gambar |
| 🖼️ **scikit-image** | Pengolah gambar pelengkap | Membaca dan me-resize gambar dataset menjadi 15×15 |
| 🤖 **scikit-learn** | Perangkat machine learning | Membagi data, melatih SVM dan MLP, mencari parameter terbaik (GridSearchCV), menghitung akurasi |
| 📦 **pickle** | Bawaan Python | Menyimpan dan memuat model hasil training |
| 📁 **os** | Bawaan Python | Mengatur path dan membaca isi folder |

## 🤖 Klasifikasi Gambar (SVM)

Membedakan gambar `empty` dan `not_empty`.

```mermaid
flowchart LR
    A[📁 Dataset] --> B[📐 Resize 15x15] --> C[✂️ Split 80:20] --> D[🔍 GridSearchCV] --> E[✅ Akurasi 100% data uji]
```

<div align="center"><img src="dokumentasi/17_classification.png" width="80%" /></div>

## 😄 Deteksi Emosi Wajah

Menebak emosi `angry`, `happy`, `sad`, dan `surprise` secara langsung lewat webcam.

```mermaid
flowchart LR
    A[📁 FER2013] --> B[📍 468 titik wajah] --> C[✂️ Split 80:20] --> D[🧠 MLP] --> E[🎥 Webcam]
```

**Akurasi: 74,7%** pada 3.394 data uji (4 emosi).

<table>
<tr><th width="50%">📍 Wajah Terdeteksi</th><th width="50%">📊 Hasil Evaluasi</th></tr>
<tr><td><img src="dokumentasi/19_deteksi_wajah.png" width="100%" /></td><td><img src="dokumentasi/20_akurasi.png" width="100%" /></td></tr>
</table>

| Emosi | Precision | Recall | F1-score |
|---|---|---|---|
| 😠 angry | 0.61 | 0.59 | 0.60 |
| 😄 happy | 0.88 | 0.86 | 0.87 |
| 😢 sad | 0.62 | 0.69 | 0.66 |
| 😲 surprise | 0.79 | 0.73 | 0.76 |

| File di `face_cllasification/` | Fungsi |
|---|---|
| `utils.py` | Mengambil titik wajah dari gambar |
| `prepare_data.py` | Mengubah dataset menjadi angka (`data.txt`) |
| `train_model.py` | Melatih dan menyimpan model (`model.pkl`) |
| `test_model.py` | Deteksi emosi lewat webcam, tampilan asli dan hasil berdampingan |

## 📚 Materi

<details>
<summary><b>Klik untuk lihat 18 latihan</b></summary>

| No | File | Materi |
|----|------|--------|
| 01 | `01.io_image.py` | Membaca dan menyimpan gambar |
| 02 | `02.io_video.py` | Membaca video |
| 03 | `03.io_webcam.py` | Akses webcam |
| 04 | `04.crop.py` | Crop gambar |
| 05 | `05.color_Space.py` | Konversi ruang warna |
| 06 | `06.blur.py` | Blur |
| 07 | `07.global_threshold.py` | Global threshold |
| 08 | `08.adaptive_threshold.py` | Adaptive threshold |
| 09 | `09.edge.py` | Deteksi tepi |
| 10 | `10.draw.py` | Menggambar bentuk dan teks |
| 11 | `11.contour.py` | Deteksi kontur |
| 12 | `12.util.py` | Fungsi bantu |
| 13 | `13.utilwithrectangle.py` | Deteksi warna dengan bounding box |
| 14 | `14.face_anonymizer.py` | Menyamarkan wajah pada gambar |
| 15 | `15.face_anonymizer_webcam.py` | Menyamarkan wajah lewat webcam |
| 16 | `16.text_detection.py` | Deteksi teks |
| 17 | `17.image_classifier.py` | Klasifikasi gambar dengan SVM |
| 18 | `18.infer.py` | Prediksi gambar memakai model SVM |

</details>

## 🚀 Cara Menjalankan

```bash
git clone https://github.com/ikfinaarzaqii/Python.git
cd Python
python -m venv .venv
.venv\Scripts\activate
pip install opencv-python mediapipe scikit-learn scikit-image numpy easyocr
python 01.io_image.py
```

Ganti nama file sesuai latihan yang ingin dijalankan. Untuk jendela webcam, tekan `q` untuk keluar.

### Menjalankan deteksi emosi

1. Download [FER2013](https://www.kaggle.com/datasets/msambare/fer2013), lalu taruh folder `train` di `face_cllasification/data/`.
2. Jalankan perintah berikut (PowerShell):

```powershell
cd face_cllasification
Invoke-WebRequest -Uri "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task" -OutFile "face_landmarker.task"
python prepare_data.py
python train_model.py
python test_model.py
```

## 🙌 Referensi

[OpenCV tutorial for beginners](https://www.youtube.com/results?search_query=Felipe+Tambasco+OpenCV+tutorial+for+beginners) oleh Felipe Tambasco.

[Emotion detection with Python, OpenCV and Scikit Learn](https://www.youtube.com/watch?v=h0LoewzGzhc) oleh Computer Vision Engineer.

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:A855F7,100:4C1D95&height=110&section=footer" width="100%" />
