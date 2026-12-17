"""
Exemples d'Utilisation Programmatique
Montrer comment utiliser le système en code Python
"""

# 📝 EXEMPLES D'UTILISATION PROGRAMMATIQUE

## Exemple 1: Charger et Analyser un Fichier Audio

```python
from src.audio_processor import AudioProcessor
from src.classifier import HeartSoundClassifier
import numpy as np

# Initialiser le processeur
processor = AudioProcessor(sr=8000)

# Charger un fichier audio
audio_file = 'heart_sound/train/healthy/patient_001.wav'
y, sr = processor.load_audio(audio_file)

print(f"Durée: {len(y)/sr:.2f}s")
print(f"Sample Rate: {sr}Hz")

# Prétraiter
y_clean = processor.preprocess_signal(y)

# Extraire les features
features = processor.get_all_features(y)
print(f"Features extraites: {len(features)}")

# Visualiser le spectrogramme
S_db, freqs, t = processor.get_spectrogram(y)
print(f"Spectrogramme shape: {S_db.shape}")
```

---

## Exemple 2: Boucler sur Tous les Patients

```python
from data.data_loader import DataLoader
from src.audio_processor import AudioProcessor

# Charger les données
loader = DataLoader('.')
patients = loader.get_patient_list()

print(f"Total patients: {len(patients)}")

# Boucler sur chaque patient
processor = AudioProcessor(sr=8000)

for patient_id in patients[:5]:  # 5 premiers patients
    info = loader.get_patient_info(patient_id)
    label = loader.get_label_for_patient(patient_id)
    files = loader.get_patient_files(patient_id)
    
    print(f"\nPatient: {patient_id}")
    print(f"  Label: {label}")
    print(f"  Files: {len(files)}")
    
    # Analyser le premier fichier
    if files:
        filepath = files[0]['path']
        try:
            y, sr = processor.load_audio(filepath)
            features = processor.get_all_features(y)
            print(f"  Features extracted: {len(features)}")
        except Exception as e:
            print(f"  Error: {e}")
```

---

## Exemple 3: Entraîner et Tester le Modèle

```python
from src.audio_processor import AudioProcessor
from src.classifier import HeartSoundClassifier
from data.data_loader import DataLoader
import numpy as np

# Charger données
loader = DataLoader('.')
processor = AudioProcessor(sr=8000)

# Extraire features et labels
X = []
y = []

for patient_id in loader.get_patient_list():
    files = loader.get_patient_files(patient_id)
    label = 0 if loader.get_label_for_patient(patient_id) == 'healthy' else 1
    
    if files:
        try:
            audio_path = files[0]['path']
            y_audio, sr = processor.load_audio(audio_path)
            features = processor.get_all_features(y_audio)
            X.append(features)
            y.append(label)
        except:
            pass

X = np.array(X)
y = np.array(y)

print(f"Dataset: {X.shape[0]} samples, {X.shape[1]} features")

# Créer et entraîner le classificateur
clf = HeartSoundClassifier(model_type='random_forest')
metrics = clf.train(X, y, test_size=0.2)

print(f"\nAccuracy: {metrics['val_accuracy']:.4f}")
print(f"Precision: {metrics['val_precision']:.4f}")
print(f"Recall: {metrics['val_recall']:.4f}")
print(f"F1-Score: {metrics['val_f1']:.4f}")

# Sauvegarder
clf.save_model('models/my_model.pkl')
```

---

## Exemple 4: Prédictions sur Nouveaux Fichiers

```python
from src.audio_processor import AudioProcessor
from src.classifier import HeartSoundClassifier

# Charger le modèle entraîné
clf = HeartSoundClassifier()
clf.load_model('models/classifier_random_forest.pkl')

# Nouveau fichier à analyser
processor = AudioProcessor(sr=8000)
y, sr = processor.load_audio('heart_sound/train/healthy/patient_001.wav')
features = processor.get_all_features(y)

# Prédire
prediction, probabilities = clf.predict(features)

print(f"Prédiction: {'Sain' if prediction[0] == 0 else 'Pathologique'}")
print(f"Confiance: {max(probabilities[0])*100:.2f}%")
print(f"P(Sain): {probabilities[0][0]*100:.2f}%")
print(f"P(Pathologique): {probabilities[0][1]*100:.2f}%")
```

---

## Exemple 5: Batch Analysis (Analyser plusieurs fichiers)

```python
from src.audio_processor import AudioProcessor
from src.classifier import HeartSoundClassifier
from pathlib import Path
import csv

# Charger modèle
clf = HeartSoundClassifier()
clf.load_model('models/classifier_random_forest.pkl')

processor = AudioProcessor(sr=8000)

# Analyser tous les fichiers dans un dossier
results = []
audio_dir = Path('heart_sound/train/healthy')

for audio_file in audio_dir.glob('*.wav'):
    try:
        # Charger et analyser
        y, sr = processor.load_audio(str(audio_file))
        features = processor.get_all_features(y)
        
        # Prédire
        prediction, probabilities = clf.predict(features)
        
        # Stocker résultat
        result = {
            'filename': audio_file.name,
            'prediction': 'Sain' if prediction[0] == 0 else 'Pathologique',
            'confidence': f"{max(probabilities[0])*100:.2f}%",
            'prob_healthy': f"{probabilities[0][0]*100:.2f}%",
            'prob_unhealthy': f"{probabilities[0][1]*100:.2f}%"
        }
        results.append(result)
        print(f"✓ {audio_file.name}: {result['prediction']}")
        
    except Exception as e:
        print(f"✗ {audio_file.name}: {e}")

# Exporter en CSV
with open('results.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)
```

---

## Exemple 6: Accéder aux Features Individuelles

```python
from src.audio_processor import AudioProcessor
import matplotlib.pyplot as plt

processor = AudioProcessor(sr=8000)

# Charger audio
y, sr = processor.load_audio('heart_sound/train/healthy/patient_001.wav')

# Features individuelles
mfcc = processor.extract_mfcc_features(y, n_mfcc=13)
fft = processor.extract_fft_features(y, n_features=64)
energy = processor.extract_energy_features(y, n_frames=10)
spectral = processor.extract_spectral_features(y)

print(f"MFCC shape: {mfcc.shape}")
print(f"FFT shape: {fft.shape}")
print(f"Energy shape: {energy.shape}")
print(f"Spectral keys: {list(spectral.keys())}")

# Visualiser MFCC
plt.figure(figsize=(10, 4))
plt.imshow(mfcc, aspect='auto', cmap='viridis')
plt.colorbar(label='Amplitude')
plt.title('MFCC Coefficients')
plt.xlabel('Time Frames')
plt.ylabel('MFCC Coefficients')
plt.tight_layout()
plt.show()
```

---

## Exemple 7: Comparer Deux Modèles

```python
from src.audio_processor import AudioProcessor
from src.classifier import HeartSoundClassifier
from data.data_loader import DataLoader
import numpy as np

# Préparer données
loader = DataLoader('.')
processor = AudioProcessor(sr=8000)

X = []
y = []

for patient_id in loader.get_patient_list()[:20]:  # 20 patients
    files = loader.get_patient_files(patient_id)
    label = 0 if loader.get_label_for_patient(patient_id) == 'healthy' else 1
    
    if files:
        try:
            y_audio, sr = processor.load_audio(files[0]['path'])
            features = processor.get_all_features(y_audio)
            X.append(features)
            y.append(label)
        except:
            pass

X = np.array(X)
y = np.array(y)

# Entraîner Random Forest
print("=" * 50)
print("RANDOM FOREST")
print("=" * 50)
clf_rf = HeartSoundClassifier(model_type='random_forest')
metrics_rf = clf_rf.train(X, y)
print(f"Accuracy: {metrics_rf['val_accuracy']:.4f}")
print(f"F1-Score: {metrics_rf['val_f1']:.4f}")

# Entraîner SVM
print("\n" + "=" * 50)
print("SVM")
print("=" * 50)
clf_svm = HeartSoundClassifier(model_type='svm')
metrics_svm = clf_svm.train(X, y)
print(f"Accuracy: {metrics_svm['val_accuracy']:.4f}")
print(f"F1-Score: {metrics_svm['val_f1']:.4f}")

# Comparer
print("\n" + "=" * 50)
print("COMPARAISON")
print("=" * 50)
if metrics_rf['val_accuracy'] > metrics_svm['val_accuracy']:
    print("✓ Random Forest est meilleur")
else:
    print("✓ SVM est meilleur")
```

---

## Exemple 8: Exporter les Résultats

```python
from src.audio_processor import AudioProcessor
from src.classifier import HeartSoundClassifier
from src.classifier import ClassificationResult
from datetime import datetime
import json

# Charger modèle
clf = HeartSoundClassifier()
clf.load_model('models/classifier_random_forest.pkl')

processor = AudioProcessor(sr=8000)

# Analyser
y, sr = processor.load_audio('heart_sound/train/healthy/patient_001.wav')
features = processor.get_all_features(y)
prediction, probabilities = clf.predict(features)

# Créer résultat
result = ClassificationResult(
    prediction=prediction[0],
    probability_healthy=probabilities[0][0],
    probability_unhealthy=probabilities[0][1],
    filename='patient_001.wav',
    label='healthy'
)

# Exporter en JSON
export_data = {
    'timestamp': datetime.now().isoformat(),
    'result': result.to_dict(),
    'metadata': {
        'model': 'classifier_random_forest',
        'audio_duration': f"{len(y)/sr:.2f}s",
        'sample_rate': sr
    }
}

with open('result_export.json', 'w') as f:
    json.dump(export_data, f, indent=2)

print(json.dumps(export_data, indent=2))
```

---

## Conventions

```python
# Labels
0 = 'healthy' (sain)
1 = 'unhealthy' (pathologique)

# Fichiers audio
Format: .wav
Sample Rate: 8000 Hz (converti auto si différent)
Channels: Mono
```

---

**Prêt à explorer le code! 💪**
