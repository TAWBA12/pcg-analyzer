"""
Guide Détaillé d'Utilisation - Application d'Analyse des PCG
Tutoriel complet pour démarrer avec le projet
"""

# 🫀 GUIDE D'UTILISATION COMPLÈTE

## Phase 1: Configuration Initiale

### 1.1 Installation de Python et des dépendances

```bash
# Naviguer vers le répertoire du projet
cd c:\Users\PC\Downloads\dataset projet module\projet

# Créer un environnement virtuel (recommandé)
python -m venv venv

# Activer l'environnement
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

### 1.2 Valider la structure des données

```bash
python validate_data.py
```

Cela va vérifier que:
- ✓ Les répertoires train/val existent
- ✓ Healthy/Unhealthy sont créés
- ✓ Les fichiers .wav sont valides
- ✓ La durée des fichiers est appropriée

Exemple de sortie:
```
✅ VALIDATION DE LA STRUCTURE DES DONNÉES
📂 Vérification des répertoires...
  ✓ heart_sound/train/healthy
  ✓ heart_sound/train/unhealthy
  ✓ heart_sound/val/healthy
  ✓ heart_sound/val/unhealthy

🔍 Vérification des fichiers audio...
  train/healthy: 50 fichier(s)
  train/unhealthy: 45 fichier(s)
  val/healthy: 10 fichier(s)
  val/unhealthy: 10 fichier(s)

✅ Structure validée avec succès!
```

---

## Phase 2: Entraînement du Modèle

### 2.1 Lancer l'entraînement

```bash
python train_model.py
```

### 2.2 Comprendre le processus d'entraînement

Le script va:

1. **Charger les données**
   - Parcourir tous les répertoires
   - Identifier les patients
   - Compter les fichiers sains vs pathologiques

2. **Extraire les features**
   - Charger chaque fichier audio
   - Appliquer un filtre passe-bande (25-400 Hz)
   - Calculer:
     - MFCC (13 coefficients × 2 = 26 features)
     - FFT (64 features)
     - Énergie par frame (10 features)
   - **Total**: ~150 features par fichier

3. **Entraîner le modèle**
   - Split 80% train / 20% validation
   - Normaliser les features (StandardScaler)
   - Entraîner Random Forest (100 arbres)
   - Calculer les métriques

4. **Afficher les résultats**

Exemple de sortie:
```
📊 ENTRAÎNEMENT DU MODÈLE DE CLASSIFICATION

📁 Chargement des données depuis: c:\...

📊 Statistiques des données:
  • Total patients: 115
  • Patients sains: 60
  • Patients pathologiques: 55
  • Total fichiers: 230

📊 Extraction des features pour 115 patients...

✓ 115 échantillons avec 150 features extraits
  • Sains: 60
  • Pathologiques: 55

🤖 Entraînement du modèle random_forest...

📈 Résultats d'entraînement:
  • Accuracy Entraînement: 0.9231
  • Accuracy Validation: 0.8913
  • Precision: 0.8889
  • Recall: 0.8750
  • F1-Score: 0.8819
  • AUC-ROC: 0.8956

📊 Matrice de confusion:
     Prédiction
        Sain  Disease
Sain    24      2
Disease  2     15

💾 Modèle sauvegardé: models/classifier_random_forest.pkl
✅ Entraînement terminé!
```

---

## Phase 3: Utilisation de l'Interface Graphique

### 3.1 Lancer l'application

```bash
python main.py
```

### 3.2 Interface Principale

L'application s'ouvre avec une interface comportant:

```
┌─────────────────────────────────────────────────────────┐
│ ❤️ PCG Analyzer                                         │
├──────────┬──────────────────────────────────────────────┤
│  GAUCHE  │              CENTRE                          │
│          │                                              │
│ ❤️ PCG   │  [Onglets]                                  │
│ Analyzer │  📊Visualisation │ 📋Résultats │           │
│          │                                              │
│ Sélection│  Graphiques:                                │
│ du       │  - Forme d'onde                            │
│ Patient  │  - Spectrogramme Mel                       │
│          │                                              │
│ Patient: │  Résultats:                                │
│ [Liste ▼]│  - Prédiction (Sain/Anomalie)             │  
│          │  - Probabilités détaillées                |
│ 🔍Analyser│  - Historique                             │
│          │                                              │
│ Fichiers │                                              │
│ [Liste]  │                                              │
│          │                                              │
│Statistiques:                                            │
│ • Total: 115                                            │
│ • Sains: 60                                             │
│ • Pathologiques: 55                                     │
└──────────┴──────────────────────────────────────────────┘
```

### 3.3 Utilisation Étape par Étape

#### Étape 1: Sélectionner un Patient
1. Cliquez sur le ComboBox "Patient ID"
2. Sélectionnez un patient (ex: "patient_001")
3. Les informations s'affichent:
   - ID: patient_001
   - Catégorie: Sain
   - Nbr Fichiers: 3

#### Étape 2: Sélectionner un Fichier Audio
1. Dans la liste "Fichiers Audio", cliquez sur un fichier (ex: "patient_001_1.wav")
2. Le signal audio s'affiche dans l'onglet "Visualisation"
   - Graphique 1: Forme d'onde brute
   - Graphique 2: Spectrogramme Mel

#### Étape 3: Analyser le Signal
1. Cliquez sur le bouton "🔍 Analyser Patient"
2. L'application va:
   - Charger le fichier audio
   - Extraire les features
   - Utiliser le modèle pour prédire
   - Afficher les résultats
3. Basculer automatiquement vers l'onglet "Résultats"

#### Étape 4: Interpréter les Résultats
1. **Prédiction Principale**: 
   - "✓ SON SAIN" (vert) ou "⚠ ANOMALIE DÉTECTÉE" (rouge)
2. **Confiance**: Barre de progression 0-100%
3. **Probabilités Détaillées**:
   - Probabilité Sain: XX.XX%
   - Probabilité Pathologique: XX.XX%
4. **Historique**: Tableau des analyses précédentes

### 3.4 Exemple d'Utilisation

**Scénario: Analyser un patient suspect**

```
1. Ouvrir l'application
   $ python main.py

2. Sélectionner patient_042 (pathologique)
   │ ComboBox: patient_042 ▼
   │ Info: "Catégorie: Pathologique, 2 fichiers"

3. Sélectionner le fichier patient_042_1.wav
   │ Visualisation montre:
   │ - Forme d'onde avec patterns typiques des anomalies
   │ - Spectrogramme avec concentrations d'énergie anormales

4. Cliquer sur "🔍 Analyser Patient"
   │ Status bar: "Analyse en cours..."
   │ Après 2-3 secondes...

5. Voir les résultats
   │ ⚠ ANOMALIE DÉTECTÉE
   │ Confiance: [████████░░] 86%
   │ Probabilité Sain: 14.23%
   │ Probabilité Pathologique: 85.77%
```

---

## Phase 4: Interprétation Clinique

### 4.1 Comprendre les Résultats

**Prédiction Positive (Anomalie Détectée)**
- Confiance > 80%: Très probable anomalie
- Confiance 60-80%: Probable anomalie
- Confiance 50-60%: Incertain

**Prédiction Négative (Son Sain)**
- Confiance > 80%: Très probablement normal
- Confiance 60-80%: Probablement normal
- Confiance 50-60%: Incertain

### 4.2 Limitations Importantes ⚠️

- ⚠️ Ce système est pour **recherche et éducation**
- ⚠️ Ne pas utiliser pour diagnostic clinique direct
- ⚠️ Les résultats doivent être validés par des cardiologues
- ⚠️ Performance dépend de la qualité du modèle entraîné

---

## Phase 5: Personnalisation et Extension

### 5.1 Changer le Modèle (SVM au lieu de Random Forest)

Dans `train_model.py`, modifier:
```python
classifier = train_classifier(str(project_dir), model_type='svm')
```

Puis relancer l'entraînement.

### 5.2 Ajouter de Nouvelles Features

Dans `src/audio_processor.py`, ajouter une méthode:
```python
def extract_custom_features(self, y=None):
    """Extraction de features personnalisées"""
    # Votre code ici
    return custom_features
```

Puis l'intégrer dans `get_all_features()`.

### 5.3 Modifier l'Interface

Fichier `ui/main_gui.py`:
- Changer les couleurs du thème
- Ajouter de nouveaux panneaux
- Modifier la disposition

```python
# Changer la couleur principale
DARK_THEME = {
    'primary': '#121212',  # Nouveau sombre
    'accent': '#FF6B6B',   # Nouveau rouge
    ...
}
```

---

## Phase 6: Troubleshooting

### Problème: "No module named 'librosa'"
```bash
pip install librosa
```

### Problème: "Aucun patient trouvé"
- Vérifier la structure heart_sound/train/healthy/unhealthy/
- Les fichiers doivent être en .wav

### Problème: "Le modèle n'a pas été entraîné"
- Exécuter d'abord: `python train_model.py`
- Vérifier que `models/classifier_random_forest.pkl` existe

### Problème: GUI ne s'ouvre pas
```bash
pip install --upgrade PyQt5
```

---

## Phase 7: Optimisation pour Production

### 7.1 Améliorer la Performance

1. **Augmenter les données**
   - Ajouter plus de fichiers audio
   - Appliquer data augmentation

2. **Tuner le modèle**
   - Ajuster n_estimators, max_depth
   - Essayer d'autres algorithmes (XGBoost, Neural Networks)

3. **Cross-validation**
   - Implémenter k-fold cross-validation
   - Évaluer la stabilité du modèle

### 7.2 Déploiement

Pour convertir en application exécutable:
```bash
pip install pyinstaller
pyinstaller --onefile main.py
```

L'exécutable sera dans `dist/main.exe`

---

## Résumé des Commandes

```bash
# Installation
pip install -r requirements.txt

# Validation
python validate_data.py

# Entraînement
python train_model.py

# Application GUI
python main.py

# Avec environnement virtuel
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

---

**Vous êtes maintenant prêt à utiliser et analyser les phonocardiogrammes!** 🫀✨
