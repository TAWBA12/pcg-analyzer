# 🫀 PCG Analyzer — Automated Heart Sound (Phonocardiogram) Analysis & Classification

> **Biomedical Signal Processing & Machine Learning desktop application (PyQt5)** for automated analysis of phonocardiograms (PCG) and cardiac anomaly detection — engineered and validated on a clinical dataset of **3,240 patients (3,541 recordings: 2,575 healthy, 665 pathological)**.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)]()
[![Signal](https://img.shields.io/badge/Signal-Librosa_%2F_Butterworth_25--400Hz-0d6e6e?style=flat-square)]()
[![ML](https://img.shields.io/badge/ML-Random_Forest_(Scikit--learn)-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)]()
[![GUI](https://img.shields.io/badge/GUI-PyQt5_Dark_Theme-41CD52?style=flat-square&logo=qt&logoColor=white)]()
[![Portfolio](https://img.shields.io/badge/Portfolio-tawba12.github.io-0f4c81?style=flat-square)](https://tawba12.github.io)

---

## 📊 Signal Processing Pipeline Visualization

![PCG Signal Processing & Mel Spectrogram](docs/pcg-analysis.png)

---

## ⚙️ Biomedical Pipeline & Features

1. **Signal Acquisition & Preprocessing (`src/audio_processor.py`)**:
   - Resampling to **8 kHz** and amplitude normalization
   - **Butterworth bandpass filtering (25–400 Hz)** isolating physiological cardiac acoustic bands (S1/S2 & murmurs) while removing baseline wander and high-frequency noise
2. **Multi-Domain Feature Extraction**:
   - **MFCC** (Mel-Frequency Cepstral Coefficients), **FFT** spectral descriptors, zero-crossing rate, and temporal/spectral energy features
3. **Classification (`src/classifier.py`)**:
   - Pre-trained **Random Forest** classifier (`models/classifier_random_forest.pkl`) predicting *Healthy* vs *Pathological* heart sounds with confidence probabilities
4. **Modern PyQt5 Desktop Interface (`ui/main_gui.py`)**:
   - Patient & recording browser (3,240 patients / 3,541 recordings)
   - Dedicated tabs: **Signal & Mel Spectrogram Visualization**, **Before/After Denoising Comparison**, and **Diagnostic Classification & History**

---

## 📁 Project Structure

```text
pcg-analyzer/
├── main.py                        # PyQt5 GUI entry point
├── train_model.py                 # Model training & evaluation pipeline
├── validate_data.py               # Dataset integrity checker
├── src/
│   ├── audio_processor.py         # Butterworth filtering, FFT, MFCC extraction
│   └── classifier.py              # Random Forest & SVM classification wrapper
├── data/
│   └── data_loader.py             # Patient & WAV recording loader
├── ui/
│   └── main_gui.py                # Dark-theme PyQt5 medical interface
├── models/
│   └── classifier_random_forest.pkl # Pre-trained Random Forest model
├── sample_audio/                  # Sample healthy & pathological WAV files for quick testing
├── docs/                          # Architecture, usage guides & signal figures
└── requirements.txt
```

---

## 🚀 Quick Start

```bash
pip install -r requirements.txt

# Launch the PyQt5 application (pre-trained model included)
python main.py
```

> **Dataset Note**: The full PhysioNet/CinC heart sound dataset (3,541 `.wav` files) is excluded from Git due to repository size limits. Place the dataset under `heart_sound/{train,val}/{healthy,unhealthy}/` to re-run `python train_model.py`, or test directly using the samples in `sample_audio/`.

---

## 📚 Additional Documentation
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) • [`docs/GUIDE_UTILISATION.md`](docs/GUIDE_UTILISATION.md) • [`docs/INTERFACE_DETAILLEE.md`](docs/INTERFACE_DETAILLEE.md) • [`docs/QUICKSTART.md`](docs/QUICKSTART.md)

---

## 👤 Author
**Tawba Gaidi** — Biomedical Engineering Student @ INTeK  
🌐 Portfolio: [tawba12.github.io](https://tawba12.github.io) • 💼 LinkedIn: [tawba-gaidi](https://www.linkedin.com/in/tawba-gaidi)
