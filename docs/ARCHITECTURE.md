"""
Architecture du Système - Analyse des PCG
Documentation de la conception technique
"""

# 🏗️ ARCHITECTURE DU SYSTÈME

## Vue d'Ensemble

```
┌─────────────────────────────────────────────────────────┐
│                    UTILISATEUR                          │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│           INTERFACE GRAPHIQUE (PyQt5)                   │
│  - Sélection Patient                                   │
│  - Visualisation Audio                                 │
│  - Résultats Classification                            │
└─────────────────────────────────────────────────────────┘
                ↓               ↓
        ┌───────────┐    ┌────────────┐
        │ Data      │    │ Audio      │
        │ Loader    │    │ Processor  │
        │           │    │            │
        │heart_sound│    │ Features   │
        │ structure │    │ extraction │
        └───────────┘    └────────────┘
                ↓               ↓
        ┌─────────────────────────────┐
        │    CLASSIFIER               │
        │  - Random Forest            │
        │  - Prédiction               │
        │  - Probabilités             │
        └─────────────────────────────┘
                ↓
        ┌─────────────────────────────┐
        │    RÉSULTATS                │
        │  - Prédiction (0 ou 1)      │
        │  - Confiance                │
        │  - Probabilités             │
        └─────────────────────────────┘
```

## Architecture en Couches (Layered Architecture)

```
┌──────────────────────────────────┐
│  COUCHE DE PRÉSENTATION          │
│  UI/GUI (PyQt5)                  │
│  - main_gui.py                   │
│  - Interface utilisateur          │
└──────────────────────────────────┘
            ↑ / ↓
┌──────────────────────────────────┐
│  COUCHE MÉTIER                    │
│  - AudioProcessor (src/)          │
│  - Classifier (src/)              │
│  - DataLoader (data/)             │
└──────────────────────────────────┘
            ↑ / ↓
┌──────────────────────────────────┐
│  COUCHE DONNÉES                  │
│  - Fichiers audio (.wav)         │
│  - Modèle sauvegardé (.pkl)      │
│  - Configuration                 │
└──────────────────────────────────┘
```

## Composants Principaux

### 1. DataLoader (data/data_loader.py)

**Responsabilité**: Gestion des données

```
DataLoader
├── __init__(data_dir)
│   └── Charge la structure des dossiers
│
├── load_data_structure()
│   ├── Parcourt train/healthy, unhealthy
│   └── Parcourt val/healthy, unhealthy
│
├── get_patient_list()        → List[str]
├── get_patient_info()        → Dict
├── get_patient_files()       → List[AudioFile]
├── get_label_for_patient()   → str
├── get_statistics()          → Dict
└── export_patient_info()     → JSON

Attributes:
├── patients: Dict[patient_id, info]
├── train_dir: Path
└── val_dir: Path
```

**Flux de données**:
```
heart_sound/
  ├── train/
  │   ├── healthy/ → patient_001, patient_002, ...
  │   └── unhealthy/ → patient_101, patient_102, ...
  └── val/
      ├── healthy/ → ...
      └── unhealthy/ → ...
              ↓
        DataLoader
              ↓
    patients = {
        'patient_001': {'category': 'healthy', 'files': [...]},
        'patient_101': {'category': 'unhealthy', 'files': [...]},
        ...
    }
```

### 2. AudioProcessor (src/audio_processor.py)

**Responsabilité**: Traitement du signal et extraction de features

```
AudioProcessor (sr=8000)
│
├── load_audio(filepath)
│   └── → (waveform, sample_rate)
│
├── preprocess_signal(y)
│   ├── Normalisation
│   └── Filtre passe-bande (25-400 Hz)
│       └── → waveform_cleaned
│
├── extract_mfcc_features(y)      → Array[n_mfcc, frames]
├── extract_fft_features(y)       → Array[n_fft, features]
├── extract_energy_features(y)    → Array[energy_frames]
├── extract_spectral_features(y)  → Dict[spectral_features]
│
├── get_all_features(y)
│   ├── Combine:
│   │   ├── MFCC (26 features)
│   │   ├── FFT (64 features)
│   │   └── Energy (10 features)
│   └── → Array[150+ features]
│
└── get_spectrogram(y)
    └── → (S_db, frequencies, time)

Traitement Interne:
y_brut (audio)
   ↓ (load_audio)
y_raw
   ↓ (preprocess_signal)
y_clean (normalized + filtered)
   ├→ MFCC: [n_mfcc, n_frames]
   ├→ FFT: [n_fft]
   ├→ Energy: [n_frames]
   └→ Spectral: [multiple features]
   ↓ (get_all_features)
features_vector [~150 dims]
```

### 3. Classifier (src/classifier.py)

**Responsabilité**: Apprentissage et prédiction

```
HeartSoundClassifier
├── __init__(model_type='random_forest')
│   ├── Create Model
│   │   ├── if 'random_forest':
│   │   │   └── RandomForestClassifier(n_estimators=100)
│   │   └── if 'svm':
│   │       └── SVC(kernel='rbf', probability=True)
│   │
│   └── Initialize scaler: StandardScaler()
│
├── train(X_train, y_train)
│   ├── Split data: 80% train, 20% val
│   ├── Normalize: X_scaled = scaler.fit_transform(X)
│   ├── Fit model: model.fit(X_scaled, y)
│   ├── Evaluate on validation set
│   ├── Calculate metrics:
│   │   ├── Accuracy
│   │   ├── Precision
│   │   ├── Recall
│   │   ├── F1-Score
│   │   ├── AUC-ROC
│   │   └── Confusion Matrix
│   └── → metrics dict
│
├── predict(X)
│   ├── Scale: X_scaled = scaler.transform(X)
│   ├── Predict: y_pred = model.predict(X_scaled)
│   └── → (prediction, probabilities)
│
├── predict_proba(X)
│   └── → [P(healthy), P(unhealthy)]
│
├── get_feature_importance()
│   └── → List[(feature_idx, importance)]
│
├── save_model(filepath)
│   └── Save: {model, scaler, params}
│
└── load_model(filepath)
    └── Load: {model, scaler, params}

Classification Workflow:
features_vector [150 dims]
   ↓
scaler.transform()
   ↓ (normalize)
features_scaled [150 dims]
   ↓
model.predict()
   ↓
prediction (0 ou 1)
└── + probabilities [P0, P1]
```

### 4. GUI Principal (ui/main_gui.py)

**Responsabilité**: Affichage et interaction utilisateur

```
HeartSoundAnalysisApp (QMainWindow)
├── Central Widget
│   └── Main Layout (Horizontal)
│       ├── LEFT PANEL (300px)
│       │   ├── PatientSelectionPanel
│       │   │   ├── ComboBox (patients)
│       │   │   ├── Analyze Button
│       │   │   ├── Patient Info
│       │   │   └── Files List
│       │   └── Statistics Frame
│       │
│       └── CENTER PANEL
│           └── QTabWidget
│               ├── Tab 1: Visualization
│               │   └── AudioVisualizationPanel
│               │       ├── Waveform plot
│               │       └── Spectrogram plot
│               │
│               └── Tab 2: Results
│                   └── ResultsPanel
│                       ├── Prediction (Sain/Disease)
│                       ├── Confidence bar
│                       ├── Probabilities
│                       └── History table
│
└── Status Bar

User Interactions Flow:
1. Select Patient
   (ComboBox changed)
   ↓ → on_patient_selected()
   ↓ → Update file list

2. Select Audio File
   (ListWidget clicked)
   ↓ → on_file_selected()
   ↓ → Load with AudioProcessor
   ↓ → Display visualization

3. Click Analyze
   (Button clicked)
   ↓ → analyze_selected_patient()
   ↓ → Extract features
   ↓ → Call classifier.predict()
   ↓ → Update results panel
   ↓ → Switch to results tab
```

## Pipeline Complet d'Exécution

```
USER OPENS APP
│
├─ Initialize
│  ├─ Load data_loader
│  ├─ Load audio_processor
│  ├─ Initialize classifier
│  └─ Create GUI
│
├─ Select Patient
│  ├─ data_loader.get_patient_list()
│  ├─ data_loader.get_patient_info()
│  └─ Update UI List
│
├─ Select Audio File
│  ├─ audio_processor.load_audio(filepath)
│  ├─ audio_processor.get_spectrogram()
│  └─ Display plots
│
├─ Click Analyze
│  ├─ audio_processor.preprocess_signal()
│  ├─ audio_processor.get_all_features()
│  ├─ classifier.predict(features)
│  ├─ Get prediction & probabilities
│  ├─ Update results display
│  └─ Show confidence bar
│
└─ View Results
   ├─ Prediction: SAIN or ANOMALIE
   ├─ Confidence: XX%
   ├─ Prob Sain: XX.XX%
   └─ Prob Maladie: XX.XX%
```

## Flux de Données en Détails

### Entraînement (train_model.py)

```
Audio Files (heartsound/train/*)
     ↓ (DataLoader)
File Paths + Labels
     ↓ (AudioProcessor - pour chaque fichier)
Extract Features [150 dims, label]
     ↓ (Collect all)
X_train [N_samples, 150], y_train [N_samples]
     ↓ (Classifier.train)
     │
     ├─ Split: X_tr, X_val, y_tr, y_val
     │
     ├─ Scaler.fit_transform(X_tr)
     │
     ├─ Model.fit(X_tr_scaled, y_tr)
     │
     ├─ Model.predict(X_val_scaled)
     │
     └─ Calculate Metrics
     ↓
metrics = {accuracy, precision, recall, f1, auc, confusion_matrix}
classifier.save() → models/classifier_random_forest.pkl
```

### Prédiction (main.py - lors du clic Analyze)

```
Audio File (user selected)
     ↓ (AudioProcessor.load_audio)
Waveform y, sr
     ↓ (AudioProcessor.preprocess_signal)
y_clean
     ↓ (AudioProcessor.get_all_features)
features [150 dims]
     ↓ (Classifier.predict)
     ├─ Scaler.transform(features)
     ├─ Model.predict_proba(features_scaled)
     ├─ Max prob → prediction (0 or 1)
     └─ probabilities → [P_sain, P_disease]
     ↓
Result = {
    'prediction': 0 or 1,
    'confidence': max(P_sain, P_disease),
    'prob_healthy': P_sain,
    'prob_unhealthy': P_disease
}
     ↓
Update UI
├─ Change label color (green if 0, red if 1)
├─ Update confidence bar
├─ Display probabilities
└─ Add to history table
```

## Formats de Données

### Audio Format
- **Format**: WAV PCM
- **Sample Rate**: 8000 Hz (ou auto-conversé)
- **Channels**: Mono
- **Duration**: Typiquement 5-15 secondes

### Features Vector Format
```
features = [
    mfcc_mean[0:13],        # 13 features
    mfcc_std[0:13],         # 13 features
    fft[0:20],              # 20 top freq features
    energy[0:10],           # 10 energy frames
                            # ----
                            # ~56 features
]

Peuvent être augmentées avec d'autres features spectrales:
- spectral_centroid
- spectral_rolloff
- zero_crossing_rate
- rms_energy
- chroma
```

### Model Serialization
```
Saved Model (pickle):
{
    'model': RandomForestClassifier(),
    'scaler': StandardScaler(),
    'model_type': 'random_forest',
    'is_trained': True,
    'params': {
        'train_accuracy': 0.92,
        'val_accuracy': 0.89,
        'val_precision': 0.88,
        'val_recall': 0.87,
        'val_f1': 0.88,
        'val_auc_roc': 0.89,
        'confusion_matrix': [[24, 2], [2, 15]]
    }
}
```

## Performance et Scalabilité

### Complexité Temporelle
- **Feature Extraction**: O(n) où n = durée audio en samples
- **Prédiction**: O(1) (tree traversal)
- **GUI Update**: O(1)

### Complexité Spatiale
- **Features**: ~150 dims × 8 bytes = ~1.2 KB par sample
- **Model**: ~500 KB (Random Forest)

### Bottlenecks Potentiels
1. **Feature Extraction** (la plus lente)
   - Librosa FFT/MFCC computation
   - Solution: Paralléliser avec multiprocessing

2. **IO Disque**
   - Chargement de fichiers WAV
   - Solution: Précacher en mémoire

3. **Affichage Plots**
   - Matplotlib rendering
   - Solution: Utiliser OpenGL backend

## Integration Points

### 1. Ajouter un Nouveau Modèle
```python
# Modifier Classifier.__init__
elif self.model_type == 'xgboost':
    return XGBClassifier(...)
```

### 2. Ajouter de Nouvelles Features
```python
# Modifier AudioProcessor.get_all_features()
new_features = extract_my_features(y)
all_features = np.concatenate([..., new_features])
```

### 3. Changer le Dataset
```python
# Modifier paths dans DataLoader
self.train_dir = Path(data_dir) / 'my_data' / 'train'
```

---

## Améliorations Futures

1. **Performance**
   - Multi-GPU training avec TensorFlow
   - Caching des features
   - Async loading

2. **Fonctionnalités**
   - Export des résultats (PDF)
   - Batch analysis
   - Real-time audio analysis

3. **Robustesse**
   - Error handling avancé
   - Model versioning
   - Logging complet

4. **Interface**
   - Plusieurs thèmes
   - Dark mode toggle
   - Modes statistiques avancés

---

**Architecture: Modulaire, Extensible, et Maintainable** ✨
