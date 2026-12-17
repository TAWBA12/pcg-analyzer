"""
Module pour le chargement et la gestion des données
Gestion des fichiers audio et des labels
"""

import os
import numpy as np
from pathlib import Path
import json


class DataLoader:
    """Classe pour charger et gérer les données"""
    
    def __init__(self, data_dir):
        """
        Initialise le chargeur de données
        
        Args:
            data_dir (str): Répertoire racine des données
        """
        self.data_dir = Path(data_dir)
        if self.data_dir.name.lower() == 'heart_sound' and self.data_dir.exists():
            self.heart_sound_dir = self.data_dir
        else:
            direct = self.data_dir / 'heart_sound'
            if direct.exists():
                self.heart_sound_dir = direct
            else:
                found = next(self.data_dir.rglob('heart_sound'), None)
                self.heart_sound_dir = found if found is not None else direct

        self.train_dir = self.heart_sound_dir / 'train'
        self.val_dir = self.heart_sound_dir / 'val'
        
        self.patients = {}
        self.load_data_structure()
    
    def load_data_structure(self):
        """Charge la structure des données et identifie les patients"""
        for subset in ['train', 'val']:
            subset_dir = self.train_dir if subset == 'train' else self.val_dir
            
            if not subset_dir.exists():
                continue
            
            for label_dir in ['healthy', 'unhealthy']:
                label_path = subset_dir / label_dir
                
                if not label_path.exists():
                    continue
                
                # Parcourir les fichiers audio
                for audio_file in label_path.glob('*.wav'):
                    patient_id = audio_file.stem
                    
                    if patient_id not in self.patients:
                        self.patients[patient_id] = {
                            'healthy': [],
                            'unhealthy': [],
                            'category': None
                        }
                    
                    file_info = {
                        'path': str(audio_file),
                        'subset': subset,
                        'label': label_dir
                    }
                    
                    if label_dir == 'healthy':
                        self.patients[patient_id]['healthy'].append(file_info)
                        self.patients[patient_id]['category'] = 'healthy'
                    else:
                        self.patients[patient_id]['unhealthy'].append(file_info)
                        self.patients[patient_id]['category'] = 'unhealthy'
    
    def get_patient_list(self):
        """Retourne la liste des patients"""
        return sorted(list(self.patients.keys()))
    
    def get_patient_info(self, patient_id):
        """
        Retourne les informations d'un patient
        
        Args:
            patient_id (str): ID du patient
            
        Returns:
            dict: Informations du patient
        """
        return self.patients.get(patient_id, {})
    
    def get_patient_files(self, patient_id):
        """
        Retourne tous les fichiers audio d'un patient
        
        Args:
            patient_id (str): ID du patient
            
        Returns:
            list: Liste des fichiers audio
        """
        patient_info = self.get_patient_info(patient_id)
        files = []
        
        if patient_info.get('healthy'):
            files.extend(patient_info['healthy'])
        if patient_info.get('unhealthy'):
            files.extend(patient_info['unhealthy'])
        
        return files
    
    def get_label_for_patient(self, patient_id):
        """
        Retourne le label (catégorie) d'un patient
        
        Args:
            patient_id (str): ID du patient
            
        Returns:
            str: 'healthy' ou 'unhealthy'
        """
        return self.patients.get(patient_id, {}).get('category', 'unknown')
    
    def get_statistics(self):
        """Retourne des statistiques sur les données"""
        total_patients = len(self.patients)
        healthy_count = sum(1 for p in self.patients.values() if p.get('category') == 'healthy')
        unhealthy_count = sum(1 for p in self.patients.values() if p.get('category') == 'unhealthy')
        
        total_files = 0
        for patient_info in self.patients.values():
            total_files += len(patient_info.get('healthy', []))
            total_files += len(patient_info.get('unhealthy', []))
        
        return {
            'total_patients': total_patients,
            'healthy_patients': healthy_count,
            'unhealthy_patients': unhealthy_count,
            'total_files': total_files
        }
    
    def export_patient_info(self, filepath):
        """Exporte les informations des patients en JSON"""
        export_data = {}
        
        for patient_id, info in self.patients.items():
            export_data[patient_id] = {
                'category': info['category'],
                'files': len(info.get('healthy', [])) + len(info.get('unhealthy', [])),
                'healthy_samples': len(info.get('healthy', [])),
                'unhealthy_samples': len(info.get('unhealthy', []))
            }
        
        with open(filepath, 'w') as f:
            json.dump(export_data, f, indent=2)


class AudioFile:
    """Classe pour représenter un fichier audio"""
    
    def __init__(self, filepath, label, patient_id=None):
        """
        Initialise un fichier audio
        
        Args:
            filepath (str): Chemin du fichier audio
            label (str): Label ('healthy', 'unhealthy')
            patient_id (str): ID du patient (optionnel)
        """
        self.filepath = filepath
        self.label = label
        self.patient_id = patient_id
        self.filename = os.path.basename(filepath)
        self.label_numeric = 0 if label.lower() == 'healthy' else 1
    
    def exists(self):
        """Vérifie si le fichier existe"""
        return os.path.exists(self.filepath)
