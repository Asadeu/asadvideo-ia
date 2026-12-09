# Asadvidéo IA : ma première vraie vidéo

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Asadeu/asadvideo-ia/blob/main/premiere_video.ipynb)

Génère un clip vidéo de 5 secondes à partir d'une description texte, grâce au modèle **LTX-Video** (Lightricks) exécuté sur un GPU **Modal**.

## Contenu

- `premiere_video.ipynb` : notebook guidé, à ouvrir dans Google Colab ou Jupyter. Exécute les cases dans l'ordre.
- `first_video.py` : le programme Modal seul, pour une utilisation en ligne de commande.

## Prérequis

Un compte sur [modal.com](https://modal.com), puis **Settings > API Tokens > New Token** (gardez le Token ID et le Token Secret).

## Utilisation en ligne de commande

```bash
pip install modal
modal setup
modal run first_video.py --prompt "a physiotherapist shows a gentle back stretch in a bright clinic, warm morning light"
modal volume get asad-out premiere_video.mp4 .
```

Le premier lancement est long (téléchargement du modèle). Le coût GPU d'un test est de quelques centimes de dollar.
