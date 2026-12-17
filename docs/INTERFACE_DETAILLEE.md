"""
GUIDE VISUEL DE L'INTERFACE GRAPHIQUE
Description détaillée de chaque composant et interaction
"""

# 🖥️ GUIDE VISUEL DE L'INTERFACE GRAPHIQUE

## 🎨 Vue d'Ensemble

```
┌─────────────────────────────────────────────────────────────────────────┐
│  Analyse des Phonocardiogrammes (PCG) - Détection d'Anomalies Cardiaques │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌────────────────────┐  ┌──────────────────────────────────────────┐  │
│  │                    │  │                                          │  │
│  │   PANNEAU GAUCHE   │  │   PANNEAU CENTRAL (ONGLETS)             │  │
│  │    (300px)         │  │                                          │  │
│  │                    │  │  ┌────────────┬───────────────────────┐ │  │
│  │  ┌──────────────┐  │  │  │📊           │ 📋                  │ │  │
│  │  │ ❤️ PCG       │  │  │  │Visualisation│ Résultats           │ │  │
│  │  │ Analyzer     │  │  │  │             │                     │ │  │
│  │  └──────────────┘  │  │  ├─────────────┴───────────────────────┤ │  │
│  │                    │  │  │                                     │ │  │
│  │  ┌──────────────┐  │  │  │ [Contenu de l'onglet actif]        │ │  │
│  │  │ Patient ID:  │  │  │  │                                     │ │  │
│  │  │ [patient_001 │  │  │  │                                     │ │  │
│  │  │     ▼]       │  │  │  │                                     │ │  │
│  │  └──────────────┘  │  │  │                                     │ │  │
│  │                    │  │  │                                     │ │  │
│  │  ┌──────────────┐  │  │  │                                     │ │  │
│  │  │🔍 Analyser  │  │  │  │                                     │ │  │
│  │  │  Patient    │  │  │  │                                     │ │  │
│  │  └──────────────┘  │  │  │                                     │ │  │
│  │                    │  │  └─────────────────────────────────────┤ │  │
│  │  Informations:     │  │                                        │ │  │
│  │  ID: patient_001   │  │                                        │ │  │
│  │  Catégorie: Sain   │  └────────────────────────────────────────┘ │  │
│  │  Fichiers: 3       │                                             │  │
│  │                    │                                             │  │
│  │  Fichiers Audio:   │                                             │  │
│  │  ├─ patient_001_1.wav                                            │  │
│  │  ├─ patient_001_2.wav                                            │  │
│  │  └─ patient_001_3.wav                                            │  │
│  │                    │                                             │  │
│  │  Statistiques:     │                                             │  │
│  │  • Total: 115      │                                             │  │
│  │  • Sains: 60       │                                             │  │
│  │  • Pathologiques:55│                                             │  │
│  │                    │                                             │  │
│  └────────────────────┘                                             │  │
│                                                                     │  │
│  Prêt | Sélectionnez un patient pour commencer                     │  │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🎨 Couleurs et Thème

### Palette de Couleurs
```
Élément              │ Couleur       │ Utilisation
─────────────────────┼───────────────┼─────────────────────────
Fond Principal       │ #1e1e1e (noir)│ Arrière-plan
Fond Secondaire      │ #2d2d2d       │ Panneaux secondaires
Accent Principal     │ #0078d4 (bleu)│ Boutons, texte important
Accent Vert          │ #107c10       │ Réussite, son sain
Accent Rouge         │ #f7443e       │ Danger, anomalie
Texte Principal      │ #ffffff       │ Texte ordinaire
Texte Secondaire     │ #b0b0b0       │ Texte faible
Bordures             │ #3d3d3d       │ Séparations
```

### Gradient de Statut
```
SON SAIN              INCERTAIN             ANOMALIE
🟢 Vert             🟡 Ambré              🔴 Rouge
#107c10 → #FFD700 → #f7443e
```

---

## 📱 Panneaux Détaillés

### PANNEAU GAUCHE: Sélection et Contrôle

#### 1. Titre du Projet
```
┌──────────────────────────────┐
│         ❤️ PCG Analyzer      │  
│         (Titre rouge)        │
└──────────────────────────────┘
Font: Segoe UI, 16pt Bold
Color: Red (#f7443e)
Margin: 15px top/bottom
```

#### 2. ComboBox Patient
```
┌──────────────────────────────┐
│ Patient ID:                  │
│ [Sélectionner un patient...▼]│
└──────────────────────────────┘
Contient:
- Sélectionner un patient...
- patient_001
- patient_002
- patient_003
- ...
- patient_115

Événement: on_patient_selected()
```

#### 3. Bouton Analyser
```
┌──────────────────────────────┐
│    🔍 Analyser Patient       │
│   (Bouton bleu)              │
│   Font: Bold, 11pt           │
│   Height: 40px               │
└──────────────────────────────┘

États:
- Normal: #0078d4
- Hover: #106ebe
- Pressed: #005a9e

Événement: analyze_selected_patient()
```

#### 4. Information Patient
```
┌──────────────────────────────┐
│   Informations               │
├──────────────────────────────┤
│ Patient ID: patient_042      │
│ Catégorie: Pathologique      │
│ Nbr Fichiers: 2              │
│                              │
│ (Texte gris)                 │
└──────────────────────────────┘
```

#### 5. Liste Fichiers Audio
```
┌──────────────────────────────┐
│   Fichiers Audio             │
├──────────────────────────────┤
│ ☑ patient_042_1.wav          │
│ ☐ patient_042_2.wav          │
│ ☐ patient_042_3.wav          │
│                              │
│ (Items cliquables)           │
│ (Scrollable)                 │
└──────────────────────────────┘

Événement: on_file_selected()
```

#### 6. Statistiques Globales
```
┌──────────────────────────────┐
│   Statistiques               │
├──────────────────────────────┤
│ • Total Patients: 115        │
│ • Sains: 60                  │
│ • Pathologiques: 55          │
│ • Total Fichiers: 230        │
│                              │
│ (Texte petit, gris)          │
└──────────────────────────────┘
```

---

### PANNEAU CENTRAL: Onglet 1 - VISUALISATION

#### Affichage Dual Panel
```
┌─────────────────────────────────────────────────────────────┐
│                 Visualisation du Signal Audio               │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  GRAPHIQUE 1: FORME D'ONDE                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │                                                     │   │
│  │     Amplitude                                      │   │
│  │      ▲                                             │   │
│  │      │      ╱╲    ╱╲    ╱╲                         │   │
│  │      │    ╱╲  ╲  ╱  ╲  ╱  ╲                        │   │
│  │    0 ├──╱──╲──╱─╱────╱─────────────────────────   │   │
│  │      │╱      ╲        Temps (s)                    │   │
│  │      └───┴──────────────────────────────────────►  │   │
│  │                                                     │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  GRAPHIQUE 2: SPECTROGRAMME MEL                           │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ Fréquence (Mel)                     [Puissance (dB)]   │
│  │         ▲                          ▲ Élevée            │
│  │     256 │ ████████░░░░░░░░░░░░     │                  │
│  │         │ ████░░░░░░░░░░░░░░░░     │                 │
│  │     128 │ ░░░░░░░░████░░░░░░░░     │ Basse           │
│  │         │ ░░░░░░░░░░░░░░░░░░░░     ▼                 │
│  │       0 └──────────────────────────────────────────►  │
│  │                    Temps (s)                        │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
└─────────────────────────────────────────────────────────────┘

Interactivité:
- Zoom/Pan matplotlib (zoom maquette)
- Save figure (right-click)
```

---

### PANNEAU CENTRAL: Onglet 2 - RÉSULTATS

#### Résultats de Classification
```
┌─────────────────────────────────────────────────────────────┐
│               Résultats de Classification                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                                                      │  │
│  │           ✓ SON SAIN                               │  │
│  │          (Texte grand, vert)                       │  │
│  │                                                      │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  Confiance (%):                                            │
│  [██████████░░░░░░░░░░░░] 87%                            │
│   (ProgressBar - vert)                                    │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                                                      │  │
│  │  Probabilité - Sain:                                │  │
│  │  83.42%  (Texte vert)                               │  │
│  │                                                      │  │
│  │  Probabilité - Pathologique:                        │  │
│  │  16.58%  (Texte rouge)                              │  │
│  │                                                      │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           Historique d'Analyse                      │  │
│  ├─────────────┬──────────────┬───────────┬───────────┤  │
│  │  Patient    │ Prédiction   │ Confiance │  Heure    │  │
│  ├─────────────┼──────────────┼───────────┼───────────┤  │
│  │ patient_001 │ Sain         │    87%    │ 14:23:15  │  │
│  │ patient_042 │ Pathologique │    92%    │ 14:25:42  │  │
│  │ patient_015 │ Sain         │    76%    │ 14:27:08  │  │
│  │ ...         │ ...          │ ...       │ ...       │  │
│  └─────────────┴──────────────┴───────────┴───────────┘  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🖱️ Interactions Utilisateur

### Scénario 1: Analyser un Nouveau Patient

```
ÉTAPE 1: Sélectionner Patient
┌─────────────────────────────────┐
│ Patient ID:                     │
│ [                          ▼]   │ ← Clic ici
└─────────────────────────────────┘
        ↓ ComboBox s'ouvre
        
        [Sélectionner un patient...]
        [patient_001]      ← Clic ici
        [patient_002]
        ...
        
ÉTAPE 2: Infos Affichées Automatiquement
┌─────────────────────────────────┐
│ ID: patient_001                 │
│ Catégorie: Sain                 │
│ Fichiers: 3                     │
│                                 │
│ Fichiers Audio:                 │
│ - patient_001_1.wav ← Affichés  │
│ - patient_001_2.wav             │
│ - patient_001_3.wav             │
└─────────────────────────────────┘

ÉTAPE 3: Sélectionner et Charger Fichier
┌─────────────────────────────────┐
│ Fichiers Audio:                 │
│ [patient_001_1.wav] ← Clic      │
│  patient_001_2.wav              │
│  patient_001_3.wav              │
└─────────────────────────────────┘
        ↓ Basculer vers onglet Visualisation
    
    Waveform et Spectrogram s'affichent
    
ÉTAPE 4: Analyser
┌─────────────────────────────────┐
│ ┌─────────────────────────────┐ │
│ │ 🔍 Analyser Patient         │ │ ← Clic ici
│ └─────────────────────────────┘ │
└─────────────────────────────────┘
        ↓ Status "Analyse en cours..."
        ↓ 2-3 secondes après...
        ↓ Basculer auto vers onglet Résultats
        
    ✓ SON SAIN
    Confiance: 87%
    Proba Sain: 83.42%
    Proba Maladie: 16.58%
```

### Scénario 2: Analyser une Anomalie

```
Patient: patient_042 (Pathologique)
Fichier: patient_042_1.wav

VISUALISATION:
├─ Waveform: Patterns irréguliers visibles
└─ Spectrogram: Concentrations d'énergie anormales

APRÈS ANALYSE:
┌─────────────────────────────────┐
│  ⚠ ANOMALIE DÉTECTÉE           │ (Texte rouge)
│ Confiance: 92%                  │
│                                 │
│ Proba Sain: 8.34%              │
│ Proba Pathologique: 91.66%     │
└─────────────────────────────────┘
```

---

## 🎨 Thème et Personnalisation

### Modifier les Couleurs

Dans `ui/main_gui.py`, section `DARK_THEME`:

```python
DARK_THEME = {
    'primary': '#1e1e1e',        # Fond noir
    'secondary': '#2d2d2d',      # Panneaux
    'accent': '#0078d4',         # Bleu (modificable)
    'accent_light': '#107c10',   # Vert (modificable)
    'text': '#ffffff',           # Blanc texte
    'text_secondary': '#b0b0b0', # Gris texte
    'border': '#3d3d3d',         # Bordures
    'success': '#107c10',        # Succès (vert)
    'danger': '#f7443e',         # Danger (rouge)
    'warning': '#ff8c00'         # Avertissement (orange)
}
```

### Exemples de Modifications

```python
# Changer en thème clair
'primary': '#ffffff',
'secondary': '#f5f5f5',
'text': '#000000',

# Changer couleur accent en rouge
'accent': '#FF6B6B',

# Changer en thème vert
'accent': '#2ecc71',
'accent_light': '#27ae60',
```

---

## ⌨️ Raccourcis Clavier (Potentiels)

```
Ctrl+O    Ouvrir fichier audio
Ctrl+A    Analyser patient sélectionné
Ctrl+E    Exporter résultats
Ctrl+Z    Annuler
Ctrl+Q    Quitter l'app
```

(À implémenter selon besoin)

---

## 📊 Barre d'État

```
┌────────────────────────────────────────────────────────────┐
│ Prêt | Sélectionnez un patient pour commencer            │
└────────────────────────────────────────────────────────────┘

Messages possibles:
- "Prêt | Sélectionnez un patient pour commencer"
- "Patient sélectionné: patient_001 (3 fichier(s))"
- "Fichier chargé: patient_001_1.wav | Durée: 10.45s"
- "Analyse en cours..."
- "Analyse terminée | Prédiction: Sain"
- "Erreur lors du chargement du fichier"
```

---

## 🎯 Points d'Interaction Clés

| Élément | Type | Événement | Action |
|---------|------|-----------|--------|
| ComboBox Patient | Dropdown | Changed | Update file list |
| File List | ListView | Clicked | Load & display audio |
| Analyze Button | Button | Clicked | Extract features & predict |
| Visualization Tab | Tab | Clicked | Show plots |
| Results Tab | Tab | Clicked | Show results |
| Confidence Bar | ProgressBar | - | Auto-update value |

---

## 📐 Dimensions et Layout

```
Fenêtre principale:
├── Largeur: 1400px
├── Hauteur: 900px
└── Resizable: Oui

Panneau Gauche:
├── Largeur: 300px (max)
├── Min: 250px
└── Contenu: Vertical Layout

Panneau Central:
├── Largeur: Flexible
├── Stretches: Oui
└── Contenu: Tabs

Visualisation:
├── Hauteur: 600px
└── DPI: 100 (matplotlib)

Tableau Historique:
├── Hauteur max: 200px
└── Columns: 4
```

---

**Interface Moderne, Fluide et Intuitive! ✨**
