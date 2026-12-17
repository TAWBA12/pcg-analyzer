"""
Script de validation de la structure des données
Vérifie que tous les fichiers audio sont présents et valides
"""

import os
import sys
import json
from pathlib import Path
import librosa

def validate_data_structure(data_dir):
    """
    Valide la structure des données
    
    Args:
        data_dir (str): Répertoire principal du projet
        
    Returns:
        dict: Rapport de validation
    """
    print("\n" + "="*60)
    print("VALIDATION DE LA STRUCTURE DES DONNEES")
    print("="*60)
    
    data_dir = Path(data_dir)
    heart_sound_dir = data_dir / "heart_sound"
    if not heart_sound_dir.exists():
        found = next(data_dir.rglob('heart_sound'), None)
        if found is not None:
            heart_sound_dir = found

    report = {
        'valid': True,
        'errors': [],
        'warnings': [],
        'stats': {}
    }
    
    # Vérifier la structure
    required_dirs = [
        heart_sound_dir / 'train' / 'healthy',
        heart_sound_dir / 'train' / 'unhealthy',
        heart_sound_dir / 'val' / 'healthy',
        heart_sound_dir / 'val' / 'unhealthy'
    ]
    
    print("\nVerification des repertoires...")
    for full_path in required_dirs:
        try:
            display_path = str(full_path.relative_to(data_dir))
        except ValueError:
            display_path = str(full_path)
        if full_path.exists():
            print(f"  OK {display_path}")
        else:
            print(f"  MISSING {display_path}!")
            report['errors'].append(f"Répertoire manquant: {display_path}")
            report['valid'] = False
    
    # Vérifier les fichiers audio
    print("\nVerification des fichiers audio...")
    audio_count = 0
    invalid_files = []
    
    for subset in ['train', 'val']:
        for category in ['healthy', 'unhealthy']:
            dir_path = heart_sound_dir / subset / category
            
            if not dir_path.exists():
                continue
            
            files = list(dir_path.glob('*.wav'))
            print(f"\n  {subset}/{category}: {len(files)} fichier(s)")
            
            for audio_file in files:
                try:
                    # Essayer de charger le fichier
                    y, sr = librosa.load(audio_file, sr=None, mono=True)
                    duration = len(y) / sr
                    
                    if duration < 0.5:
                        report['warnings'].append(f"Fichier court: {audio_file.name} ({duration:.2f}s)")
                    
                    print(f"    OK {audio_file.name} ({duration:.2f}s, {sr}Hz)")
                    audio_count += 1
                    
                except Exception as e:
                    print(f"    ERROR {audio_file.name} - ERREUR: {str(e)}")
                    invalid_files.append(audio_file.name)
                    report['errors'].append(f"Fichier invalide: {audio_file.name}")
    
    report['stats']['total_files'] = audio_count
    report['stats']['invalid_files'] = len(invalid_files)
    
    # Résumé
    print("\n" + "="*60)
    print("RESUME DE LA VALIDATION")
    print("="*60)
    print(f"\n✓ Total fichiers valides: {audio_count}")
    
    if invalid_files:
        print(f"✗ Fichiers invalides: {len(invalid_files)}")
        for f in invalid_files:
            print(f"  - {f}")
    
    if report['warnings']:
        print(f"\nWARNINGS: {len(report['warnings'])}")
        for w in report['warnings'][:5]:  # Afficher les 5 premiers
            print(f"  - {w}")
    
    if report['valid'] and audio_count > 0:
        print("\n✅ Structure validée avec succès!")
        print(f"   Vous pouvez maintenant entraîner le modèle:")
        print("   $ python train_model.py")
    else:
        print("\n❌ Erreurs détectées! Veuillez corriger la structure.")
    
    return report


if __name__ == '__main__':
    project_dir = Path(__file__).parent
    
    print("Validateur de Structure - Phonocardiogrammes")
    
    report = validate_data_structure(str(project_dir))
    
    if not report['valid']:
        sys.exit(1)
