# YouTube Downloader Pro

Application de téléchargement de vidéos YouTube avec interface graphique moderne.

## Installation

1. Installer les dépendances:
```bash
pip install -r requirements.txt
```

2. Lancer l'application:
```bash
python youtube_downloader.py
```

## Fonctionnalités

- ✅ Téléchargement de vidéos YouTube en différentes qualités (360p, 480p, 720p, 1080p)
- ✅ Conversion en MP3 pour l'audio uniquement
- ✅ Support de plusieurs formats (MP4, MP3, WEBM, MKV)
- ✅ Barre de progression en temps réel
- ✅ Affichage de la vitesse de téléchargement et du temps restant
- ✅ Interface graphique moderne avec dégradé de couleurs
- ✅ Boutons de contrôle: Pause, Annuler, Effacer
- ✅ Zone de logs pour suivre l'état du téléchargement

## Utilisation

1. Cliquez sur "Aucun dossier sélectionné" pour choisir le dossier de destination
2. Collez le lien YouTube dans le champ "Lien YouTube"
3. Sélectionnez le format (MP4, MP3, etc.) et la qualité
4. Cliquez sur "Télécharger"
5. Suivez la progression dans la barre et les logs

## Remarques

- **FFmpeg n'est PAS requis** pour télécharger des vidéos MP4 (l'application utilise des formats pré-fusionnés)
- Pour le format MP3, FFmpeg doit être installé sur votre système pour la conversion audio
- Sans FFmpeg, le format MP3 téléchargera l'audio dans son format original (webm, m4a, etc.)
- La fonction Pause est partiellement implémentée (limitation de yt-dlp)
- L'application utilise yt-dlp, une version améliorée de youtube-dl

## Installation de FFmpeg (optionnel)

Si vous souhaitez convertir en MP3:

**Windows:**
1. Télécharger FFmpeg depuis https://ffmpeg.org/download.html
2. Extraire et ajouter le dossier `bin` au PATH système

**Linux:**
```bash
sudo apt install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

## Dépendances

- Python 3.7+
- yt-dlp
- tkinter (inclus avec Python)
