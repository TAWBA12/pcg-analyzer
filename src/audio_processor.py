"""
Module de traitement du signal audio pour les phonocardiogrammes (PCG)
Extraction de features et prétraitement des signaux cardiaques
"""

import numpy as np
import librosa
from scipy import signal
from scipy.fft import fft
import warnings
warnings.filterwarnings('ignore')


class AudioProcessor:
    """Classe pour le traitement et l'analyse des signaux cardiaques"""
    
    def __init__(self, sr=8000):
        """
        Initialise le processeur audio
        
        Args:
            sr (int): Fréquence d'échantillonnage (Hz)
        """
        self.sr = sr
        self.y = None
        self.S = None
        
    def load_audio(self, file_path):
        """
        Charge un fichier audio
        
        Args:
            file_path (str): Chemin du fichier audio
            
        Returns:
            tuple: (signal audio, fréquence d'échantillonnage)
        """
        try:
            y, sr = librosa.load(file_path, sr=self.sr, mono=True)
            self.y = y
            self.sr = sr
            return y, sr
        except Exception as e:
            raise Exception(f"Erreur lors du chargement du fichier: {str(e)}")
    
    def preprocess_signal(self, y=None, apply_filter=True):
        """
        Prétraitement du signal (normalisation et filtrage)
        
        Args:
            y (array): Signal audio (optionnel, utilise self.y par défaut)
            apply_filter (bool): Appliquer le filtre passe-bande
            
        Returns:
            array: Signal prétraité
        """
        if y is None:
            y = self.y
            
        if y is None:
            raise ValueError("Aucun signal audio fourni")
        
        # Normalisation
        y = y / (np.max(np.abs(y)) + 1e-8)
        
        # Filtre passe-bande (25-400 Hz pour les sons cardiaques)
        if apply_filter:
            sos = signal.butter(4, [25, 400], 'bandpass', fs=self.sr, output='sos')
            y = signal.sosfilt(sos, y)
        
        return y
    
    def extract_mfcc_features(self, y=None, n_mfcc=13):
        """
        Extraction des coefficients MFCC (Mel-Frequency Cepstral Coefficients)
        
        Args:
            y (array): Signal audio
            n_mfcc (int): Nombre de coefficients MFCC
            
        Returns:
            array: Features MFCC (shape: n_mfcc, n_frames)
        """
        if y is None:
            y = self.y
            
        if y is None:
            raise ValueError("Aucun signal audio fourni")
        
        mfcc = librosa.feature.mfcc(y=y, sr=self.sr, n_mfcc=n_mfcc)
        return mfcc
    
    def extract_fft_features(self, y=None, n_features=64):
        """
        Extraction des features FFT
        
        Args:
            y (array): Signal audio
            n_features (int): Nombre de features à extraire
            
        Returns:
            array: Magnitude du spectre FFT
        """
        if y is None:
            y = self.y
            
        if y is None:
            raise ValueError("Aucun signal audio fourni")
        
        # Calcul de la FFT
        fft_vals = fft(y)
        magnitude = np.abs(fft_vals)[:len(y)//2]
        
        # Rééchantillonnage à n_features points
        if len(magnitude) > n_features:
            indices = np.linspace(0, len(magnitude)-1, n_features).astype(int)
            magnitude = magnitude[indices]
        else:
            pad_size = n_features - len(magnitude)
            magnitude = np.pad(magnitude, (0, pad_size), mode='constant')
        
        return magnitude
    
    def extract_energy_features(self, y=None, n_frames=10):
        """
        Extraction de l'énergie par frames
        
        Args:
            y (array): Signal audio
            n_frames (int): Nombre de frames
            
        Returns:
            array: Énergie par frame
        """
        if y is None:
            y = self.y
            
        if y is None:
            raise ValueError("Aucun signal audio fourni")
        
        # Calcul du spectrogramme
        S = librosa.feature.melspectrogram(y=y, sr=self.sr)
        # Énergie en dB
        S_db = librosa.power_to_db(S, ref=np.max)
        
        # Extraction de n_frames valeurs
        frame_energies = librosa.feature.mfcc(S=S_db, n_mfcc=1).flatten()
        
        if len(frame_energies) > n_frames:
            indices = np.linspace(0, len(frame_energies)-1, n_frames).astype(int)
            frame_energies = frame_energies[indices]
        else:
            pad_size = n_frames - len(frame_energies)
            frame_energies = np.pad(frame_energies, (0, pad_size), mode='constant')
        
        return frame_energies
    
    def extract_spectral_features(self, y=None):
        """
        Extraction de features spectrales avancées
        
        Args:
            y (array): Signal audio
            
        Returns:
            dict: Dictionnaire contenant diverses features spectrales
        """
        if y is None:
            y = self.y
            
        if y is None:
            raise ValueError("Aucun signal audio fourni")
        
        features = {}
        
        # Centroïde spectral
        features['spectral_centroid'] = librosa.feature.spectral_centroid(y=y, sr=self.sr)[0]
        
        # Rolloff spectral
        features['spectral_rolloff'] = librosa.feature.spectral_rolloff(y=y, sr=self.sr)[0]
        
        # ZCR (Zero Crossing Rate)
        features['zero_crossing_rate'] = librosa.feature.zero_crossing_rate(y)[0]
        
        # RMS Energy
        features['rms_energy'] = librosa.feature.rms(y=y)[0]
        
        # Chroma features
        features['chroma'] = librosa.feature.chroma_stft(y=y, sr=self.sr)
        
        return features
    
    def get_all_features(self, y=None, n_mfcc=13, n_fft_features=64, n_energy_frames=10):
        """
        Extraction de toutes les features pour la classification
        
        Args:
            y (array): Signal audio
            n_mfcc (int): Nombre de coefficients MFCC
            n_fft_features (int): Nombre de features FFT
            n_energy_frames (int): Nombre de frames pour l'énergie
            
        Returns:
            array: Vecteur de features concaténées
        """
        if y is None:
            y = self.y
            
        if y is None:
            raise ValueError("Aucun signal audio fourni")
        
        # Prétraitement
        y_processed = self.preprocess_signal(y, apply_filter=True)
        
        # Extraction de features
        mfcc = self.extract_mfcc_features(y_processed, n_mfcc=n_mfcc)
        mfcc_mean = np.mean(mfcc, axis=1)
        mfcc_std = np.std(mfcc, axis=1)
        
        fft_features = self.extract_fft_features(y_processed, n_features=n_fft_features)
        energy_features = self.extract_energy_features(y_processed, n_frames=n_energy_frames)
        
        # Combinaison de toutes les features
        all_features = np.concatenate([
            mfcc_mean,
            mfcc_std,
            fft_features[:20],  # Limiter les features FFT
            energy_features[:10]  # Limiter les features d'énergie
        ])
        
        return all_features
    
    def get_spectrogram(self, y=None):
        """
        Calcul du spectrogramme pour la visualisation
        
        Args:
            y (array): Signal audio
            
        Returns:
            tuple: (spectrogramme en dB, fréquences, temps)
        """
        if y is None:
            y = self.y
            
        if y is None:
            raise ValueError("Aucun signal audio fourni")
        
        # Calcul du spectrogramme
        S = librosa.feature.melspectrogram(y=y, sr=self.sr, n_mels=128)
        S_db = librosa.power_to_db(S, ref=np.max)
        
        # Axes de temps et fréquence
        frames = range(S_db.shape[1])
        t = librosa.frames_to_time(frames, sr=self.sr)
        
        mel_freqs = librosa.mel_frequencies(n_mels=128, fmax=self.sr/2)
        
        return S_db, mel_freqs, t
