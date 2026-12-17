"""
DÉMARRAGE RAPIDE - 5 minutes pour commencer
Quick Start Guide pour les impatients
"""

# ⚡ DÉMARRAGE RAPIDE EN 5 MINUTES

## 1️⃣ Installation (2 min)

```bash
# 1. Naviguer au dossier
cd c:\Users\PC\Downloads\dataset projet module\projet

# 2. Créer environnement virtuel
python -m venv venv
venv\Scripts\activate

# 3. Installer dépendances
pip install -r requirements.txt
```

## 2️⃣ Valider les Données (1 min)

```bash
python validate_data.py
```

Vous devriez voir ✓ pour tous les répertoires.

## 3️⃣ Entraîner le Modèle (1 min)

```bash
python train_model.py
```

Attendez le message: "✅ Entraînement terminé!"

## 4️⃣ Lancer l'Application (1 min)

```bash
python main.py
```

## ✅ C'est Prêt!

Vous pouvez maintenant:
1. 👤 Sélectionner un patient
2. 🎵 Choisir un fichier audio
3. 🔍 Cliquer "Analyser"
4. 📊 Voir les résultats

---

## Fichiers Importants

| Fichier | Utilité |
|---------|---------|
| `main.py` | Lance l'application |
| `train_model.py` | Entraîne le modèle |
| `validate_data.py` | Valide la structure |
| `requirements.txt` | Dépendances Python |

---

## Troubleshooting Rapide

| Erreur | Solution |
|--------|----------|
| `No module named 'librosa'` | `pip install librosa` |
| `Directory not found` | Créer `heart_sound/train/healthy` etc. |
| GUI ne s'ouvre pas | `pip install --upgrade PyQt5` |

---

## Commandes Utiles

```bash
# Démarrer l'app
python main.py

# Entraîner le modèle
python train_model.py

# Valider les données
python validate_data.py

# Désactiver venv
deactivate

# Réactiver venv
venv\Scripts\activate
```

---

**Vous êtes maintenant lancé! 🚀**

Pour plus de détails, consultez `GUIDE_UTILISATION.md`
