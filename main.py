"""
Point d'entrée principal de l'application
Gestion du démarrage et de la configuration
"""

import sys
import os
from pathlib import Path

# Ajouter le répertoire du projet au chemin Python
project_dir = Path(__file__).parent
sys.path.insert(0, str(project_dir))

from ui.main_gui import HeartSoundAnalysisApp
from PyQt5.QtWidgets import QApplication


def main():
    """Lance l'application GUI"""
    data_dir = project_dir / "heart_sound"
    if not data_dir.exists():
        found = next(project_dir.rglob('heart_sound'), None)
        if found is not None:
            data_dir = found

    if not data_dir.exists():
        print(f"⚠️  Répertoire des données non trouvé: {project_dir}")
        print(f"💡 Assurez-vous que le répertoire 'heart_sound' existe dans: {project_dir}")
        sys.exit(1)
    
    print("🚀 Démarrage de l'application d'analyse des PCG...")
    print(f"📁 Répertoire des données: {data_dir}")
    
    app = QApplication(sys.argv)
    window = HeartSoundAnalysisApp(str(project_dir))
    window.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
