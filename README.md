# DPA Finance 360°

Plateforme de pilotage financier du projet Tanger II (Détroit Plasturgie Automobile).
Cas pédagogique fictif, réalisé par Inass Mouichou et Fatima Zahrae Chakib, 5e année génie financier.

## Contenu

| Fichier | Rôle |
|---|---|
| `streamlit_app.py` | Affiche la plateforme dans Streamlit |
| `index.html` | La plateforme complète |
| `static/` | Le film, en 1080p et en 720p, découpé en morceaux recollés au démarrage, et la voix de Nour |
| `.streamlit/config.toml` | Autorise Streamlit à servir le film |
| `requirements.txt` | Version de Streamlit |

## Essayer sur son ordinateur

    pip install -r requirements.txt
    streamlit run streamlit_app.py

## Mettre en ligne

1. Envoyer **tout** le dossier sur GitHub, y compris `static/` et `.streamlit/`.
   `.streamlit` est un dossier caché : sur Mac, l'afficher avec Cmd + Maj + point.
   Autre solution : sur GitHub, « Add file », « Create new file », nommer le fichier
   `.streamlit/config.toml` et y coller le contenu du fichier.
2. Sur share.streamlit.io, garder `streamlit_app.py` comme fichier principal, puis choisir « Reboot app ».
3. Ouvrir le lien et lancer le film. S'il est introuvable, `static/` ou `.streamlit/config.toml` manque.

## Crédits

Vidéos : Mixkit (Stock Video Free License). Musique : composition originale. Voix : synthèse vocale macOS.
Les images du film sont des illustrations : elles ne montrent pas l'usine DPA.
