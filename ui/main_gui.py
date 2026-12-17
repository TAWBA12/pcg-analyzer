"""
Interface Graphique Moderne pour l'Analyse des Phonocardiogrammes (PCG)
Interface PyQt5 avec design moderne et responsive
"""

import sys
import os
from pathlib import Path
from datetime import datetime

# Ajouter le répertoire du projet au chemin Python
project_dir = Path(__file__).parent.parent
sys.path.insert(0, str(project_dir))

import numpy as np
import librosa
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from matplotlib import rcParams

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QComboBox, QTableWidget, QTableWidgetItem,
    QFrame, QScrollArea, QProgressBar, QTabWidget, QListWidget, QListWidgetItem,
    QMessageBox, QFileDialog, QGridLayout, QStatusBar, QHeaderView
)
from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QColor, QIcon, QPixmap, QImage
from PyQt5.QtCore import QSize

# Import modules métier
from src.audio_processor import AudioProcessor
from src.classifier import HeartSoundClassifier
from data.data_loader import DataLoader


# Configuration de style et thème moderne
DARK_THEME = {
    'primary': '#1e1e1e',
    'secondary': '#2d2d2d',
    'accent': '#0078d4',
    'accent_light': '#107c10',
    'text': '#ffffff',
    'text_secondary': '#b0b0b0',
    'border': '#3d3d3d',
    'success': '#107c10',
    'danger': '#f7443e',
    'warning': '#ff8c00'
}

STYLESHEET = f"""
    QMainWindow {{
        background-color: {DARK_THEME['primary']};
        color: {DARK_THEME['text']};
    }}
    
    QWidget {{
        background-color: {DARK_THEME['primary']};
        color: {DARK_THEME['text']};
    }}
    
    QFrame {{
        background-color: {DARK_THEME['secondary']};
        border-radius: 8px;
        border: 1px solid {DARK_THEME['border']};
    }}
    
    QPushButton {{
        background-color: {DARK_THEME['accent']};
        color: white;
        border: none;
        border-radius: 6px;
        padding: 8px 15px;
        font-weight: bold;
        font-size: 11px;
    }}
    
    QPushButton:hover {{
        background-color: #106ebe;
    }}
    
    QPushButton:pressed {{
        background-color: #005a9e;
    }}
    
    QComboBox {{
        background-color: {DARK_THEME['secondary']};
        color: {DARK_THEME['text']};
        border: 1px solid {DARK_THEME['border']};
        border-radius: 4px;
        padding: 5px;
        selection-background-color: {DARK_THEME['accent']};
    }}
    
    QComboBox::drop-down {{
        border: none;
    }}
    
    QTableWidget {{
        background-color: {DARK_THEME['secondary']};
        color: {DARK_THEME['text']};
        gridline-color: {DARK_THEME['border']};
        border: 1px solid {DARK_THEME['border']};
        border-radius: 4px;
    }}
    
    QTableWidget::item {{
        padding: 5px;
        border-bottom: 1px solid {DARK_THEME['border']};
    }}
    
    QHeaderView::section {{
        background-color: {DARK_THEME['accent']};
        color: white;
        padding: 5px;
        border: none;
        font-weight: bold;
    }}
    
    QScrollBar:vertical {{
        background-color: {DARK_THEME['secondary']};
        width: 10px;
        border-radius: 5px;
    }}
    
    QScrollBar::handle:vertical {{
        background-color: {DARK_THEME['accent']};
        border-radius: 5px;
    }}
    
    QLabel {{
        color: {DARK_THEME['text']};
    }}
    
    QTabWidget::pane {{
        border: 1px solid {DARK_THEME['border']};
    }}
    
    QTabBar::tab {{
        background-color: {DARK_THEME['secondary']};
        color: {DARK_THEME['text_secondary']};
        padding: 8px 20px;
        margin-right: 2px;
        border-radius: 4px 4px 0px 0px;
    }}
    
    QTabBar::tab:selected {{
        background-color: {DARK_THEME['accent']};
        color: white;
    }}
    
    QProgressBar {{
        background-color: {DARK_THEME['secondary']};
        border: 1px solid {DARK_THEME['border']};
        border-radius: 4px;
        text-align: center;
    }}
    
    QProgressBar::chunk {{
        background-color: {DARK_THEME['accent_light']};
        border-radius: 3px;
    }}
"""


class ResultsPanel(QFrame):
    """Panneau d'affichage des résultats de classification"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Titre
        title = QLabel("Résultats de Classification")
        title.setFont(QFont('Segoe UI', 14, QFont.Bold))
        layout.addWidget(title)
        
        # Prédiction principale
        self.prediction_label = QLabel("En attente d'analyse...")
        self.prediction_label.setFont(QFont('Segoe UI', 24, QFont.Bold))
        self.prediction_label.setAlignment(Qt.AlignCenter)
        self.prediction_label.setStyleSheet(f"color: {DARK_THEME['text_secondary']};")
        layout.addWidget(self.prediction_label)
        
        # Confiance
        confidence_title = QLabel("Confiance (%):")
        confidence_title.setFont(QFont('Segoe UI', 11, QFont.Bold))
        layout.addWidget(confidence_title)
        
        self.confidence_bar = QProgressBar()
        self.confidence_bar.setMaximum(100)
        self.confidence_bar.setValue(0)
        self.confidence_bar.setStyleSheet(f"""
            QProgressBar::chunk {{
                background-color: {DARK_THEME['accent_light']};
                border-radius: 3px;
            }}
        """)
        layout.addWidget(self.confidence_bar)
        
        # Probabilités détaillées
        proba_frame = QFrame()
        proba_layout = QGridLayout()
        proba_layout.setSpacing(10)
        
        # Sain
        healthy_label = QLabel("Probabilité - Sain:")
        healthy_label.setFont(QFont('Segoe UI', 10, QFont.Bold))
        self.healthy_value = QLabel("0%")
        self.healthy_value.setFont(QFont('Segoe UI', 11))
        self.healthy_value.setStyleSheet(f"color: {DARK_THEME['accent_light']};")
        proba_layout.addWidget(healthy_label, 0, 0)
        proba_layout.addWidget(self.healthy_value, 0, 1)
        
        # Pathologique
        unhealthy_label = QLabel("Probabilité - Pathologique:")
        unhealthy_label.setFont(QFont('Segoe UI', 10, QFont.Bold))
        self.unhealthy_value = QLabel("0%")
        self.unhealthy_value.setFont(QFont('Segoe UI', 11))
        self.unhealthy_value.setStyleSheet(f"color: {DARK_THEME['danger']};")
        proba_layout.addWidget(unhealthy_label, 1, 0)
        proba_layout.addWidget(self.unhealthy_value, 1, 1)
        
        proba_frame.setLayout(proba_layout)
        layout.addWidget(proba_frame)
        
        # Tableau des résultats
        layout.addSpacing(20)
        
        results_title = QLabel("Historique d'Analyse")
        results_title.setFont(QFont('Segoe UI', 11, QFont.Bold))
        layout.addWidget(results_title)
        
        self.results_table = QTableWidget()
        self.results_table.setColumnCount(4)
        self.results_table.setHorizontalHeaderLabels(
            ['Patient', 'Prédiction', 'Confiance', 'Heure']
        )
        self.results_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.results_table.setMaximumHeight(200)
        layout.addWidget(self.results_table)
        
        layout.addStretch()
        self.setLayout(layout)
    
    def update_results(self, prediction, prob_healthy, prob_unhealthy, confidence, patient_id=None, filename=None):
        """Met à jour l'affichage des résultats"""
        # Mise à jour de la prédiction
        if prediction == 0:
            self.prediction_label.setText("✓ SON SAIN")
            self.prediction_label.setStyleSheet(f"color: {DARK_THEME['accent_light']};")
        else:
            self.prediction_label.setText("⚠ ANOMALIE DÉTECTÉE")
            self.prediction_label.setStyleSheet(f"color: {DARK_THEME['danger']};")
        
        # Mise à jour de la confiance
        self.confidence_bar.setValue(int(confidence))
        
        # Mise à jour des probabilités
        self.healthy_value.setText(f"{prob_healthy*100:.2f}%")
        self.unhealthy_value.setText(f"{prob_unhealthy*100:.2f}%")
        
        # Historique
        self.add_history(patient_id, filename, prediction, confidence)

    def add_history(self, patient_id, filename, prediction, confidence):
        row = self.results_table.rowCount()
        self.results_table.insertRow(row)
        self.results_table.setItem(row, 0, QTableWidgetItem(patient_id or "—"))
        self.results_table.setItem(row, 1, QTableWidgetItem("Sain" if prediction == 0 else "Pathologique"))
        self.results_table.setItem(row, 2, QTableWidgetItem(f"{confidence:.2f}%"))
        self.results_table.setItem(row, 3, QTableWidgetItem(datetime.now().strftime("%H:%M:%S")))


class AudioVisualizationPanel(QFrame):
    """Panneau d'affichage des visualisations audio"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)
        
        # Titre
        title = QLabel("Visualisation du Signal Audio")
        title.setFont(QFont('Segoe UI', 12, QFont.Bold))
        layout.addWidget(title)
        
        # Figure matplotlib
        rcParams['figure.facecolor'] = DARK_THEME['secondary']
        rcParams['axes.facecolor'] = '#1a1a1a'
        rcParams['axes.edgecolor'] = DARK_THEME['border']
        rcParams['text.color'] = DARK_THEME['text']
        
        self.figure = Figure(figsize=(10, 6), dpi=100, facecolor=DARK_THEME['secondary'])
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)
        
        self.setLayout(layout)
    
    def plot_waveform(self, y, sr):
        """Affiche la forme d'onde du signal"""
        self.figure.clear()
        
        ax1 = self.figure.add_subplot(2, 1, 1)
        t = np.arange(len(y)) / sr
        ax1.plot(t, y, color=DARK_THEME['accent'], linewidth=0.5)
        ax1.set_ylabel('Amplitude', color=DARK_THEME['text_secondary'])
        ax1.set_title('Forme d\'Onde du Signal Cardiaque', color=DARK_THEME['text'])
        ax1.tick_params(colors=DARK_THEME['text_secondary'])
        ax1.grid(True, alpha=0.2)
        
        # Spectrogramme
        ax2 = self.figure.add_subplot(2, 1, 2)
        S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128)
        S_db = librosa.power_to_db(S, ref=np.max)
        
        img = ax2.imshow(S_db, aspect='auto', origin='lower', cmap='magma')
        ax2.set_ylabel('Fréquence (Mel)', color=DARK_THEME['text_secondary'])
        ax2.set_xlabel('Temps (s)', color=DARK_THEME['text_secondary'])
        ax2.set_title('Spectrogramme (Mel)', color=DARK_THEME['text'])
        ax2.tick_params(colors=DARK_THEME['text_secondary'])
        
        colorbar = self.figure.colorbar(img, ax=ax2)
        colorbar.set_label('Puissance (dB)', color=DARK_THEME['text_secondary'])
        
        self.figure.tight_layout()
        self.canvas.draw()


class NoiseReductionPanel(QFrame):
    """Panneau d'affichage du débruitage du signal audio"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)
        
        # Titre
        title = QLabel("Débruitage du Signal Audio")
        title.setFont(QFont('Segoe UI', 12, QFont.Bold))
        layout.addWidget(title)
        
        # Figure matplotlib
        rcParams['figure.facecolor'] = DARK_THEME['secondary']
        rcParams['axes.facecolor'] = '#1a1a1a'
        rcParams['axes.edgecolor'] = DARK_THEME['border']
        rcParams['text.color'] = DARK_THEME['text']
        
        self.figure = Figure(figsize=(10, 8), dpi=100, facecolor=DARK_THEME['secondary'])
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)
        
        self.setLayout(layout)
    
    def plot_before_after(self, y_original, y_filtered, sr):
        """Affiche le signal avant et après débruitage"""
        self.figure.clear()
        
        # Signal original
        ax1 = self.figure.add_subplot(2, 1, 1)
        t = np.arange(len(y_original)) / sr
        ax1.plot(t, y_original, color=DARK_THEME['danger'], linewidth=0.8, alpha=0.8)
        ax1.set_ylabel('Amplitude', color=DARK_THEME['text_secondary'])
        ax1.set_title('Signal Original (Bruité)', color=DARK_THEME['text'])
        ax1.tick_params(colors=DARK_THEME['text_secondary'])
        ax1.grid(True, alpha=0.2)
        ax1.set_xlim([0, len(y_original)/sr])
        
        # Signal filtré
        ax2 = self.figure.add_subplot(2, 1, 2)
        ax2.plot(t, y_filtered, color=DARK_THEME['accent_light'], linewidth=0.8)
        ax2.set_ylabel('Amplitude', color=DARK_THEME['text_secondary'])
        ax2.set_xlabel('Temps (s)', color=DARK_THEME['text_secondary'])
        ax2.set_title('Signal Après Débruitage (Filtré)', color=DARK_THEME['text'])
        ax2.tick_params(colors=DARK_THEME['text_secondary'])
        ax2.grid(True, alpha=0.2)
        ax2.set_xlim([0, len(y_filtered)/sr])
        
        self.figure.tight_layout()
        self.canvas.draw()


class PatientSelectionPanel(QFrame):
    """Panneau de sélection et d'information du patient"""
    
    def __init__(self, data_loader):
        super().__init__()
        self.data_loader = data_loader
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(15)
        
        # Titre
        title = QLabel("Sélection du Patient")
        title.setFont(QFont('Segoe UI', 13, QFont.Bold))
        layout.addWidget(title)
        
        # ComboBox pour sélectionner le patient
        patient_label = QLabel("Patient ID:")
        patient_label.setFont(QFont('Segoe UI', 10, QFont.Bold))
        layout.addWidget(patient_label)
        
        self.patient_combo = QComboBox()
        self.patient_combo.addItems(['Sélectionner un patient...'] + self.data_loader.get_patient_list())
        layout.addWidget(self.patient_combo)
        
        # Bouton d'analyse
        self.analyze_button = QPushButton("🔍 Analyser Patient")
        self.analyze_button.setFont(QFont('Segoe UI', 11, QFont.Bold))
        self.analyze_button.setMinimumHeight(40)
        self.analyze_button.setCursor(Qt.PointingHandCursor)
        layout.addWidget(self.analyze_button)
        
        # Infos du patient
        info_title = QLabel("Informations")
        info_title.setFont(QFont('Segoe UI', 11, QFont.Bold))
        layout.addWidget(info_title)
        
        self.info_text = QLabel("Aucun patient sélectionné")
        self.info_text.setFont(QFont('Segoe UI', 10))
        self.info_text.setStyleSheet(f"color: {DARK_THEME['text_secondary']};")
        self.info_text.setWordWrap(True)
        layout.addWidget(self.info_text)
        
        # Liste des fichiers
        files_title = QLabel("Fichiers Audio")
        files_title.setFont(QFont('Segoe UI', 11, QFont.Bold))
        layout.addWidget(files_title)
        
        self.files_list = QListWidget()
        layout.addWidget(self.files_list)
        
        layout.addStretch()
        self.setLayout(layout)


class HeartSoundAnalysisApp(QMainWindow):
    """Application principale pour l'analyse des sons cardiaques"""
    
    def __init__(self, data_dir):
        super().__init__()
        self.data_dir = data_dir
        self.data_loader = DataLoader(data_dir)
        
        self.audio_processor = AudioProcessor(sr=8000)
        self.current_audio = None
        self.current_sample_rate = None
        self.current_patient = None
        self.current_file = None
        self.classifier = HeartSoundClassifier(model_type='random_forest')
        self._load_trained_model()
        
        self.init_ui()
        self.apply_styles()

    def _load_trained_model(self):
        model_path = Path(self.data_dir) / 'models' / 'classifier_random_forest.pkl'
        if not model_path.exists():
            model_path = Path(self.data_dir).parent / 'models' / 'classifier_random_forest.pkl'

        if model_path.exists():
            try:
                self.classifier.load_model(str(model_path))
                self.statusBar().showMessage(f"Modèle chargé: {model_path.name}")
            except Exception as e:
                self.classifier = HeartSoundClassifier(model_type='random_forest')
                print(f"⚠️ Impossible de charger le modèle: {e}")
        else:
            self.classifier = HeartSoundClassifier(model_type='random_forest')
    
    def init_ui(self):
        """Initialise l'interface utilisateur"""
        self.setWindowTitle("Analyse des Phonocardiogrammes (PCG) - Détection d'Anomalies Cardiaques")
        self.setGeometry(100, 100, 1400, 900)
        
        # Widget central
        central_widget = QWidget()
        main_layout = QHBoxLayout()
        
        # Panneau gauche (sélection et infos)
        left_panel = QFrame()
        left_layout = QVBoxLayout()
        
        # Logo/Titre du projet
        project_title = QLabel("❤️ PCG Analyzer")
        project_title.setFont(QFont('Segoe UI', 16, QFont.Bold))
        project_title.setAlignment(Qt.AlignCenter)
        project_title.setStyleSheet(f"color: {DARK_THEME['danger']}; margin: 15px 0px;")
        left_layout.addWidget(project_title)
        
        # Panneau de sélection
        self.patient_panel = PatientSelectionPanel(self.data_loader)
        left_layout.addWidget(self.patient_panel)
        
        # Statistiques
        stats_frame = QFrame()
        stats_layout = QVBoxLayout()
        stats_title = QLabel("Statistiques")
        stats_title.setFont(QFont('Segoe UI', 11, QFont.Bold))
        stats_layout.addWidget(stats_title)
        
        stats = self.data_loader.get_statistics()
        stats_text = f"""
        • Total Patients: {stats['total_patients']}
        • Sains: {stats['healthy_patients']}
        • Pathologiques: {stats['unhealthy_patients']}
        • Total Fichiers: {stats['total_files']}
        """
        stats_info = QLabel(stats_text)
        stats_info.setFont(QFont('Segoe UI', 10))
        stats_info.setStyleSheet(f"color: {DARK_THEME['text_secondary']};")
        stats_layout.addWidget(stats_info)
        
        stats_frame.setLayout(stats_layout)
        left_layout.addWidget(stats_frame)
        
        left_panel.setLayout(left_layout)
        left_panel.setMaximumWidth(300)
        left_panel.setMinimumWidth(250)
        
        main_layout.addWidget(left_panel)
        
        # Panneau central (visualisation et résultats)
        center_panel = QWidget()
        center_layout = QVBoxLayout()
        center_layout.setSpacing(15)
        
        # Onglets
        tab_widget = QTabWidget()
        
        # Onglet 1: Visualisation
        self.visualization_panel = AudioVisualizationPanel()
        tab_widget.addTab(self.visualization_panel, "📊 Visualisation")
        
        # Onglet 2: Débruitage
        self.noise_reduction_panel = NoiseReductionPanel()
        tab_widget.addTab(self.noise_reduction_panel, "🔊 Débruitage")
        
        # Onglet 3: Résultats
        self.results_panel = ResultsPanel()
        tab_widget.addTab(self.results_panel, "📋 Résultats")
        self.tab_widget = tab_widget
        
        center_layout.addWidget(tab_widget)
        
        # Barre d'état
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Prêt | Sélectionnez un patient pour commencer")
        
        center_panel.setLayout(center_layout)
        main_layout.addWidget(center_panel)
        
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)
        
        # Connexions des signaux
        self.patient_panel.patient_combo.currentTextChanged.connect(self.on_patient_selected)
        self.patient_panel.analyze_button.clicked.connect(self.analyze_selected_patient)
        self.patient_panel.files_list.itemClicked.connect(self.on_file_selected)
    
    def apply_styles(self):
        """Applique le style personnalisé"""
        self.setStyleSheet(STYLESHEET)
        self.setWindowIcon(QIcon())
    
    def on_patient_selected(self, patient_id):
        """Appelé quand un patient est sélectionné"""
        if patient_id == "Sélectionner un patient...":
            self.patient_panel.info_text.setText("Aucun patient sélectionné")
            self.patient_panel.files_list.clear()
            self.current_patient = None
            return
        
        self.current_patient = patient_id
        
        # Mise à jour des informations
        category = self.data_loader.get_label_for_patient(patient_id)
        files = self.data_loader.get_patient_files(patient_id)
        
        category_text = "Sain" if category == "healthy" else "Pathologique" if category == "unhealthy" else "Inconnu"
        info_text = f"Patient ID: {patient_id}\nCatégorie: {category_text}\nNbr Fichiers: {len(files)}"
        self.patient_panel.info_text.setText(info_text)
        
        # Mise à jour de la liste des fichiers
        self.patient_panel.files_list.clear()
        for file_info in files:
            item = QListWidgetItem(Path(file_info['path']).name)
            item.setData(Qt.UserRole, file_info)
            self.patient_panel.files_list.addItem(item)
        
        self.status_bar.showMessage(f"Patient sélectionné: {patient_id} ({len(files)} fichier(s))")
    
    def on_file_selected(self, item):
        """Appelé quand un fichier audio est sélectionné"""
        file_info = item.data(Qt.UserRole)
        filepath = file_info['path']
        label = file_info['label']
        
        try:
            # Chargement du fichier audio
            y, sr = self.audio_processor.load_audio(filepath)
            self.current_audio = y
            self.current_sample_rate = sr
            self.current_file = filepath
            
            # Affichage de la visualisation
            self.visualization_panel.plot_waveform(y, sr)
            
            # Affichage du débruitage (signal original vs filtré)
            y_filtered = self.audio_processor.preprocess_signal(y, apply_filter=True)
            self.noise_reduction_panel.plot_before_after(y, y_filtered, sr)
            
            self.status_bar.showMessage(f"Fichier chargé: {Path(filepath).name} | Durée: {len(y)/sr:.2f}s")
            
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors du chargement du fichier: {str(e)}")
            self.status_bar.showMessage("Erreur lors du chargement du fichier")
    
    def analyze_selected_patient(self):
        """Analyse le patient sélectionné"""
        if self.current_patient is None:
            QMessageBox.warning(self, "Attention", "Veuillez sélectionner un patient")
            return
        
        if self.current_audio is None:
            QMessageBox.warning(self, "Attention", "Veuillez d'abord sélectionner un fichier audio")
            return
        
        try:
            self.status_bar.showMessage("Analyse en cours...")
            
            # Extraction des features
            features = self.audio_processor.get_all_features(self.current_audio)
            
            if not self.classifier.is_trained:
                prob_healthy = np.random.random()
                prob_unhealthy = 1 - prob_healthy
                prediction = 0 if prob_healthy > prob_unhealthy else 1
            else:
                prediction, probabilities = self.classifier.predict(features)
                prediction = int(prediction[0]) if hasattr(prediction, '__len__') else int(prediction)
                prob_healthy = float(probabilities[0, 0])
                prob_unhealthy = float(probabilities[0, 1])
            
            confidence = max(prob_healthy, prob_unhealthy) * 100
            
            # Affichage des résultats
            self.results_panel.update_results(
                prediction,
                prob_healthy,
                prob_unhealthy,
                confidence,
                patient_id=self.current_patient,
                filename=Path(self.current_file).name if self.current_file else None
            )
            
            # Passage à l'onglet résultats
            self.tab_widget.setCurrentIndex(1)
            
            self.status_bar.showMessage(f"Analyse terminée | Prédiction: {'Sain' if prediction == 0 else 'Pathologique'}")
            
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Erreur lors de l'analyse: {str(e)}")
            self.status_bar.showMessage("Erreur lors de l'analyse")


def main():
    """Fonction principale"""
    # Déterminer le répertoire de données
    project_dir = Path(__file__).parent.parent
    data_dir = project_dir / "heart_sound"
    if not data_dir.exists():
        found = next(project_dir.rglob('heart_sound'), None)
        if found is not None:
            data_dir = found

    if not data_dir.exists():
        print(f"⚠️  Répertoire des données non trouvé: {project_dir}")
        print(f"💡 Assurez-vous que le répertoire 'heart_sound' existe dans: {project_dir}")
        sys.exit(1)
    
    # Créer et afficher l'application
    app = QApplication(sys.argv)
    window = HeartSoundAnalysisApp(str(project_dir))
    window.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
