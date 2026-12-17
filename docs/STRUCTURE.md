"""
STRUCTURE COMPLÈTE DU PROJET
Index et description de tous les fichiers
"""

# 📂 STRUCTURE COMPLÈTE DU PROJET

## 🗂️ Arborescence

```
projet/
│
├── 📁 src/                          # MODULES DE TRAITEMENT DU SIGNAL
│   ├── __init__.py                 # Package init
│   ├── audio_processor.py          # ⭐ Traitement audio + extraction features
│   └── classifier.py               # ⭐ Modèles de classification (RF, SVM)
│
├── 📁 ui/                          # INTERFACE GRAPHIQUE (PyQt5)
│   ├── __init__.py                 # Package init
│   └── main_gui.py                 # ⭐ Interface graphique complète
│
├── 📁 data/                        # GESTION DES DONNÉES
│   ├── __init__.py                 # Package init
│   └── data_loader.py              # ⭐ Chargeur de données et structure
│
├── 📁 models/                      # MODÈLES ENTRAÎNÉS (généré)
│   └── classifier_random_forest.pkl # Modèle sauvegardé après entraînement
│
├── 📁 heart_sound/                 # BASE DE DONNÉES AUDIO
│   ├── train/
│   │   ├── healthy/                # Fichiers .wav - sons cardiaques sains
│   │   └── unhealthy/              # Fichiers .wav - sons cardiaques anormaux
│   └── val/
│       ├── healthy/                # Fichiers .wav - validation sains
│       └── unhealthy/              # Fichiers .wav - validation anormaux
│
├── 📄 main.py                      # ⭐ POINT D'ENTRÉE - Lance l'application GUI
├── 📄 train_model.py               # ⭐ Script d'entraînement du modèle
├── 📄 validate_data.py             # ✓ Validation de la structure des données
│
├── 📄 requirements.txt             # 📦 Dépendances Python
├── 📄 .gitignore                   # Git ignore patterns
│
├── 📄 README.md                    # 📖 Documentation principale (complet)
├── 📄 QUICKSTART.md                # ⚡ Démarrage rapide (5 min)
├── 📄 GUIDE_UTILISATION.md         # 📚 Guide détaillé (7 phases)
├── 📄 ARCHITECTURE.md              # 🏗️ Architecture et design système
├── 📄 EXEMPLES_CODE.md             # 📝 Exemples de code programmatique
├── 📄 STRUCTURE.md                 # 📂 Ce fichier
│
└── 📄 PROJECT_INFO.txt             # ℹ️ Informations du projet
```

---

## 📋 Description des Fichiers Principaux

### 🔴 Fichiers Critiques (À Toujours Avoir)

| Fichier | Ligne | Fonction |
|---------|-------|----------|
| `src/audio_processor.py` | 📊 | Traitement audio + extraction de 150+ features |
| `src/classifier.py` | 🤖 | Random Forest & SVM classification |
| `ui/main_gui.py` | 🖥️ | Interface graphique PyQt5 |
| `data/data_loader.py` | 📁 | Chargement et gestion des données |
| `main.py` | 🚀 | Lanceur de l'app GUI |
| `train_model.py` | 🎓 | Entraîneur du modèle |
| `requirements.txt` | 📦 | Dépendances (numpy, librosa, PyQt5, etc) |

### 🟡 Fichiers de Configuration

| Fichier | Contenu |
|---------|---------|
| `.gitignore` | Patterns Git (modèles, caches, etc) |

### 🟢 Fichiers de Documentation

| Fichier | Lectures | Audience |
|---------|----------|----------|
| `README.md` | 15-20 min | Tous (overview complet) |
| `QUICKSTART.md` | 5 min | Impatients |
| `GUIDE_UTILISATION.md` | 20-30 min | Utilisateurs |
| `ARCHITECTURE.md` | 15-20 min | Développeurs |
| `EXEMPLES_CODE.md` | 10-15 min | Développeurs |
| `STRUCTURE.md` | 5 min | Tous (ce fichier) |

---

## 🔧 Fichiers Détaillés

### 1️⃣ src/audio_processor.py (~380 lignes)
```
AudioProcessor class
├── __init__(sr=8000)
├── load_audio(filepath)
├── preprocess_signal(y)
├── extract_mfcc_features(y)
├── extract_fft_features(y)
├── extract_energy_features(y)
├── extract_spectral_features(y)
├── get_all_features(y)
└── get_spectrogram(y)
```
**Features**: MFCC, FFT, Energy, Spectral Features

### 2️⃣ src/classifier.py (~340 lignes)
```
HeartSoundClassifier class
├── __init__(model_type)
├── train(X, y)
├── predict(X)
├── predict_proba(X)
├── get_feature_importance()
├── save_model(filepath)
└── load_model(filepath)

ClassificationResult class
├── to_dict()
├── get_status()
└── get_confidence()
```
**Modèles**: Random Forest, SVM

### 3️⃣ ui/main_gui.py (~600 lignes)
```
HeartSoundAnalysisApp (QMainWindow)
├── PatientSelectionPanel
├── AudioVisualizationPanel
├── ResultsPanel
└── Main GUI with 2 tabs
```
**Composants**: Sélection patient, Visualisation, Résultats

### 4️⃣ data/data_loader.py (~200 lignes)
```
DataLoader class
├── __init__(data_dir)
├── load_data_structure()
├── get_patient_list()
├── get_patient_info()
├── get_patient_files()
├── get_label_for_patient()
├── get_statistics()
└── export_patient_info()

AudioFile class
├── __init__(filepath, label)
└── exists()
```
**Gestion**: Structure patients, fichiers, labels

### 5️⃣ main.py (~50 lignes)
```
main()
├── Initialize DataLoader
├── Create HeartSoundAnalysisApp
├── Show GUI
└── Run app loop
```
**Point d'entrée**: Lance l'interface graphique

### 6️⃣ train_model.py (~180 lignes)
```
extract_features_from_audio_files()
train_classifier(data_dir, model_type)
├── Load data
├── Extract features
├── Train model
├── Calculate metrics
├── Save model
└── Display results
```
**Entraînement**: Crée le modèle utilisé par l'app

### 7️⃣ validate_data.py (~120 lignes)
```
validate_data_structure(data_dir)
├── Check directories exist
├── Check audio files valid
├── Check durations reasonable
└── Report summary
```
**Validation**: S'assurer que les données sont correctes

---

## 📊 Statistiques du Projet

### Code
- **Total lignes de code**: ~1900+
- **Nombre de classes**: 8+
- **Nombre de fonctions**: 50+
- **Fichiers Python**: 7

### Documentation
- **Total pages**: 30+
- **Diagrammes**: 5+
- **Exemples**: 8+

### Features Extraites par Fichier Audio
```
Chaque fichier audio génère:
├── MFCC: 13 coeff × 2 (mean + std) = 26
├── FFT: 64 features fréquentielles
├── Energy: 10 frames d'énergie
├── Spectral: 5+ features supplémentaires
└── TOTAL: ~150 dimensions
```

### Performance Attendue
```
RandomForest avec bon dataset:
├── Accuracy: 85-95%
├── Precision: 80-90%
├── Recall: 80-90%
├── F1-Score: 80-90%
└── AUC-ROC: 0.85-0.95
```

---

## 🎯 Flux d'Utilisation Typique

```
UTILISATEUR

1. Ouvre prompt
   $ python main.py

2. Interface s'ouvre
   ├─ Liste des patients
   ├─ Sélection fichier audio
   └─ Visualisation/Résultats

3. Sélectionne patient

4. Clique sur fichier audio
   → Affichage waveform + spectrogram

5. Clique "Analyser"
   → Extraction features
   → Prédiction du modèle
   → Affichage résultats

6. Voit:
   ✓ SON SAIN ou ⚠ ANOMALIE DÉTECTÉE
   Confiance: 87%
   Probabilités détaillées
```

---

## 🔄 Workflow Complet

### Setup Initial
```
1. pip install -r requirements.txt
2. python validate_data.py          [Valider données]
3. python train_model.py            [Créer modèle]
```

### Utilisation Quotidienne
```
python main.py                        [Lancer app]
→ Interface graphique
→ Sélectionner patient
→ Analyser fichier
→ Voir résultats
```

### Développement
```
Modifier code → python main.py       [Tester changement]
              → python train_model.py [Réentraîner si besoin]
```

---

## 💾 Fichiers Générés Après Utilisation

```
After running train_model.py:
models/
└── classifier_random_forest.pkl    [Modèle entraîné]

After running validate_data.py:
(Pas de fichiers générés - just rapport console)

After GUI analysis:
(Results display in UI - pas de fichiers sauvegardés par défaut)
```

---

## 🔐 Fichiers Sensibles

- `models/classifier_random_forest.pkl` - ⚠️ Modèle critique
- `heart_sound/train/*` - ⚠️ Données d'entraînement
- Tous les fichiers `.py` - ⚠️ Source code

---

## 📦 Dépendances Externes

```
requirements.txt contient:

Données & Signal:
├── numpy==1.24.3
├── scipy==1.11.2
└── librosa==0.10.0

ML & Classification:
├── scikit-learn==1.3.0
└── joblib==1.3.1

Interface:
├── PyQt5==5.15.9
├── PyQt5-sip==12.13.0
├── matplotlib==3.8.0
└── Pillow==10.0.0

Data Processing:
└── pandas==2.0.3
```

---

## 🚀 Commandes Rapides Récap

```bash
# Setup
pip install -r requirements.txt
python validate_data.py

# Entraînement
python train_model.py

# Utilisation
python main.py

# Tests programmatiques
python -c "from src.audio_processor import AudioProcessor; print('OK')"
```

---

## 📍 Comment Naviguer le Code

### Je veux... → Allez dans

- Analyser un fichier audio
  → `src/audio_processor.py`

- Faire une prédiction
  → `src/classifier.py` + `ui/main_gui.py`

- Charger les données
  → `data/data_loader.py`

- Modifier l'interface
  → `ui/main_gui.py` (STYLESHEET section)

- Entraîner le modèle
  → `train_model.py`

- Extraire les features
  → `src/audio_processor.py` (get_all_features)

- Voir les résultats
  → `ui/main_gui.py` (ResultsPanel)

---

## 🎓 Pour Apprendre

1. **Commencer par**: `QUICKSTART.md` (5 min)
2. **Puis lire**: `README.md` (15 min)
3. **Puis explorer**: `GUIDE_UTILISATION.md` (30 min)
4. **Puis comprendre**: `ARCHITECTURE.md` (20 min)
5. **Puis programmer**: `EXEMPLES_CODE.md` (15 min)
6. **Enfin modifier**: Fichiers source `.py`

---

**Structure Complète et Organisée! ✨**
