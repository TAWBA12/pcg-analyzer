"""
Script d'entraînement du modèle de classification
À exécuter une fois avec les données disponibles
"""

import os
import sys
import numpy as np
from pathlib import Path
from tqdm import tqdm

# Ajouter le répertoire du projet au chemin Python
project_dir = Path(__file__).parent
sys.path.insert(0, str(project_dir))

from src.audio_processor import AudioProcessor
from src.classifier import HeartSoundClassifier
from data.data_loader import DataLoader


def extract_features_from_audio_files(data_loader, output=True):
    """
    Extrait les features de tous les fichiers audio
    
    Args:
        data_loader (DataLoader): Instance du chargeur de données
        output (bool): Afficher la progression
        
    Returns:
        tuple: (features, labels)
    """
    processor = AudioProcessor(sr=8000)
    
    all_features = []
    all_labels = []
    
    patients = data_loader.get_patient_list()
    
    if output:
        print(f"\nExtraction des features pour {len(patients)} patients...")
    
    for i, patient_id in enumerate(patients):
        if output:
            print(f"  [{i+1}/{len(patients)}] {patient_id}... ", end='', flush=True)
        
        files = data_loader.get_patient_files(patient_id)
        patient_label = data_loader.get_label_for_patient(patient_id)
        label = 0 if patient_label == 'healthy' else 1
        
        try:
            # Traiter le premier fichier du patient
            if files:
                filepath = files[0]['path']
                
                y, sr = processor.load_audio(filepath)
                features = processor.get_all_features(y)
                
                all_features.append(features)
                all_labels.append(label)
                
                if output:
                    print(f"OK ({len(features)} features)")
            
        except Exception as e:
            if output:
                print(f"ERROR: {str(e)}")
    
    return np.array(all_features), np.array(all_labels)


def train_classifier(data_dir, model_type='random_forest'):
    """
    Entraîne le modèle de classification
    
    Args:
        data_dir (str): Répertoire des données
        model_type (str): Type de modèle ('random_forest' ou 'svm')
    """
    print("\n" + "="*60)
    print("ENTRAINEMENT DU MODELE DE CLASSIFICATION")
    print("="*60)
    
    # Charger les données
    print(f"\nChargement des donnees depuis: {data_dir}")
    data_loader = DataLoader(data_dir)
    
    stats = data_loader.get_statistics()
    print(f"\nStatistiques des donnees:")
    print(f"  - Total patients: {stats['total_patients']}")
    print(f"  - Patients sains: {stats['healthy_patients']}")
    print(f"  - Patients pathologiques: {stats['unhealthy_patients']}")
    print(f"  - Total fichiers: {stats['total_files']}")
    
    # Extraire les features
    X, y = extract_features_from_audio_files(data_loader, output=True)
    
    print(f"\nOK {len(X)} echantillons avec {X.shape[1]} features extraits")
    print(f"  - Sains: {np.sum(y == 0)}")
    print(f"  - Pathologiques: {np.sum(y == 1)}")
    
    # Créer et entraîner le classificateur
    print(f"\nEntrainement du modele {model_type}...")
    classifier = HeartSoundClassifier(model_type=model_type)
    
    metrics = classifier.train(X, y, test_size=0.2)
    
    # Afficher les résultats
    print(f"\nResultats d'entrainement:")
    print(f"  - Accuracy Entrainement: {metrics['train_accuracy']:.4f}")
    print(f"  - Accuracy Validation: {metrics['val_accuracy']:.4f}")
    print(f"  - Precision: {metrics['val_precision']:.4f}")
    print(f"  - Recall: {metrics['val_recall']:.4f}")
    print(f"  - F1-Score: {metrics['val_f1']:.4f}")
    print(f"  - AUC-ROC: {metrics['val_auc_roc']:.4f}")
    
    # Afficher la matrice de confusion
    cm = metrics['confusion_matrix']
    print(f"\nMatrice de confusion:")
    print(f"     Prediction")
    print(f"        Sain  Disease")
    print(f"Sain    {cm[0,0]:4d}  {cm[0,1]:4d}")
    print(f"Disease {cm[1,0]:4d}  {cm[1,1]:4d}")
    
    if model_type == 'random_forest':
        print(f"\nTop 10 Features:")
        importances = classifier.get_feature_importance(n_top=10)
        for idx, (feature_idx, importance) in enumerate(importances, 1):
            print(f"  {idx}. Feature {feature_idx}: {importance:.4f}")
    
    # Sauvegarder le modèle
    model_path = Path(project_dir) / 'models' / f'classifier_{model_type}.pkl'
    os.makedirs(model_path.parent, exist_ok=True)
    
    classifier.save_model(str(model_path))
    print(f"\nSauvegarde du modele: {model_path}")
    
    print("\nEntrainement termine!")
    
    return classifier


if __name__ == '__main__':
    project_dir = Path(__file__).parent
    data_dir = project_dir / "heart_sound"
    if not data_dir.exists():
        found = next(project_dir.rglob('heart_sound'), None)
        if found:
            data_dir = found
        else:
            print(f"Erreur: Le repertoire {data_dir} n'existe pas")
            print(f"Creez le repertoire 'heart_sound' et ajoutez les fichiers audio")
            sys.exit(1)
    
    # Entraîner le modèle
    classifier = train_classifier(str(project_dir))
