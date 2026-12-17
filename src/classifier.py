"""
Module de classification pour la détection d'anomalies cardiaques
Entraînement et prédiction avec modèles de machine learning
"""

import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                             f1_score, confusion_matrix, roc_auc_score)
import warnings
warnings.filterwarnings('ignore')


class HeartSoundClassifier:
    """Classe pour la classification des sons cardiaques (sain vs pathologique)"""
    
    def __init__(self, model_type='random_forest'):
        """
        Initialise le classificateur
        
        Args:
            model_type (str): Type de modèle ('random_forest' ou 'svm')
        """
        self.model_type = model_type
        self.scaler = StandardScaler()
        self.model = self._create_model()
        self.is_trained = False
        self.params = {}
        
    def _create_model(self):
        """Crée le modèle de classification"""
        if self.model_type == 'random_forest':
            return RandomForestClassifier(
                n_estimators=100,
                max_depth=15,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                n_jobs=-1,
                class_weight='balanced'
            )
        elif self.model_type == 'svm':
            return SVC(
                kernel='rbf',
                C=1.0,
                gamma='scale',
                probability=True,
                random_state=42,
                class_weight='balanced'
            )
        else:
            raise ValueError(f"Type de modèle inválido: {self.model_type}")
    
    def train(self, X_train, y_train, test_size=0.2):
        """
        Entraîne le modèle de classification
        
        Args:
            X_train (array): Features d'entraînement (n_samples, n_features)
            y_train (array): Labels d'entraînement (0: sain, 1: pathologique)
            test_size (float): Proportion du test set
            
        Returns:
            dict: Métriques d'entraînement et de validation
        """
        # Split train/validation
        X_tr, X_val, y_tr, y_val = train_test_split(
            X_train, y_train, test_size=test_size, random_state=42, stratify=y_train
        )
        
        # Normalisation
        X_tr_scaled = self.scaler.fit_transform(X_tr)
        X_val_scaled = self.scaler.transform(X_val)
        
        # Entraînement
        self.model.fit(X_tr_scaled, y_tr)
        self.is_trained = True
        
        # Évaluation
        y_tr_pred = self.model.predict(X_tr_scaled)
        y_val_pred = self.model.predict(X_val_scaled)
        
        y_tr_proba = self.model.predict_proba(X_tr_scaled)[:, 1]
        y_val_proba = self.model.predict_proba(X_val_scaled)[:, 1]
        
        metrics = {
            'train_accuracy': accuracy_score(y_tr, y_tr_pred),
            'val_accuracy': accuracy_score(y_val, y_val_pred),
            'val_precision': precision_score(y_val, y_val_pred),
            'val_recall': recall_score(y_val, y_val_pred),
            'val_f1': f1_score(y_val, y_val_pred),
            'val_auc_roc': roc_auc_score(y_val, y_val_proba),
            'confusion_matrix': confusion_matrix(y_val, y_val_pred)
        }
        
        self.params = metrics
        return metrics
    
    def predict(self, X):
        """
        Effectue une prédiction
        
        Args:
            X (array): Features (n_samples, n_features)
            
        Returns:
            tuple: (predictions, probabilities)
        """
        if not self.is_trained:
            raise ValueError("Le modèle n'a pas été entraîné")
        
        X_scaled = self.scaler.transform(X.reshape(1, -1) if X.ndim == 1 else X)
        predictions = self.model.predict(X_scaled)
        probabilities = self.model.predict_proba(X_scaled)
        
        return predictions, probabilities
    
    def predict_proba(self, X):
        """
        Retourne les probabilités de prédiction
        
        Args:
            X (array): Features
            
        Returns:
            array: Probabilités [P(healthy), P(unhealthy)]
        """
        if not self.is_trained:
            raise ValueError("Le modèle n'a pas été entraîné")
        
        X_scaled = self.scaler.transform(X.reshape(1, -1) if X.ndim == 1 else X)
        return self.model.predict_proba(X_scaled)
    
    def get_feature_importance(self, n_top=10):
        """
        Récupère les features les plus importantes (pour Random Forest)
        
        Args:
            n_top (int): Nombre de top features à retourner
            
        Returns:
            list: Liste des importances de features
        """
        if self.model_type != 'random_forest':
            return None
        
        importances = self.model.feature_importances_
        indices = np.argsort(importances)[-n_top:][::-1]
        
        return [(i, importances[i]) for i in indices]
    
    def save_model(self, filepath):
        """
        Sauvegarde le modèle et le scaler
        
        Args:
            filepath (str): Chemin pour sauvegarder le modèle
        """
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler,
            'model_type': self.model_type,
            'is_trained': self.is_trained,
            'params': self.params
        }, filepath)
    
    def load_model(self, filepath):
        """
        Charge un modèle sauvegardé
        
        Args:
            filepath (str): Chemin du modèle à charger
        """
        data = joblib.load(filepath)
        self.model = data['model']
        self.scaler = data['scaler']
        self.model_type = data['model_type']
        self.is_trained = data['is_trained']
        self.params = data['params']


class ClassificationResult:
    """Classe pour représenter un résultat de classification"""
    
    def __init__(self, prediction, probability_healthy, probability_unhealthy, 
                 filename='', label=''):
        """
        Initialise un résultat de classification
        
        Args:
            prediction (int): Prédiction (0: sain, 1: pathologique)
            probability_healthy (float): Probabilité classe saine
            probability_unhealthy (float): Probabilité classe pathologique
            filename (str): Nom du fichier audio
            label (str): Label réel (optionnel)
        """
        self.prediction = prediction
        self.probability_healthy = probability_healthy
        self.probability_unhealthy = probability_unhealthy
        self.filename = filename
        self.label = label
        self.is_correct = None
        
        if label:
            if label.lower() == 'healthy':
                self.is_correct = prediction == 0
            elif label.lower() == 'unhealthy':
                self.is_correct = prediction == 1
    
    def get_status(self):
        """Retourne le statut en français"""
        return "Sain" if self.prediction == 0 else "Pathologique"
    
    def get_confidence(self):
        """Retourne le niveau de confiance en %"""
        return max(self.probability_healthy, self.probability_unhealthy) * 100
    
    def to_dict(self):
        """Convertit en dictionnaire"""
        return {
            'filename': self.filename,
            'prediction': self.get_status(),
            'confidence': f"{self.get_confidence():.2f}%",
            'probability_healthy': f"{self.probability_healthy*100:.2f}%",
            'probability_unhealthy': f"{self.probability_unhealthy*100:.2f}%",
            'label': self.label
        }
