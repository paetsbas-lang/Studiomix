# AudioMix Studio

Application de montage, mixage et arrangement audio multi-pistes dans le navigateur, avec isolation/suppression des voix par intelligence artificielle (Demucs).

## 🎚️ Tester l'application

Ouvrir **`index.html`** :
- soit en ligne : https://paetsbas-lang.github.io/studiomix/ (si GitHub Pages est activé),
- soit localement : télécharger le fichier et double-cliquer dessus.

Aucun serveur ni installation : tout tourne dans le navigateur (Web Audio API).

### Fonctionnalités

- Import audio par glisser-déposer (mp3, wav, ogg, flac…)
- Timeline multi-pistes avec formes d'onde, zoom, tête de lecture
- Déplacement des blocs, découpe au curseur (✂️ / touche **S**), suppression (**Suppr**)
- Par piste : volume, panoramique, Muet (M), Solo (S)
- Export du mix final en **WAV**
- Raccourcis : **Espace** = lecture/pause

## 🎤 Isolation / suppression des voix par IA

Le navigateur seul ne peut pas séparer les sources : le script `isolate.py` utilise **Demucs** (IA open source de Meta) en local, gratuitement.

```bash
pip install demucs

# Voix seule + instrumental (voix supprimée) :
python isolate.py morceau.mp3 --two-stems
# -> vocals.wav (voix isolée) et no_vocals.wav (karaoké)

# Séparation fine en 4 pistes (voix, batterie, basse, autres) :
python isolate.py morceau.mp3
```

Les pistes obtenues (dossier `separated/htdemucs/<nom>/`) s'importent ensuite dans l'application pour être mixées et exportées.

## ⚖️ Note légale

La séparation de pistes ne confère aucun droit sur les œuvres. N'utilisez l'isolation/remix que sur des contenus dont vous détenez les droits ou sous licence libre compatible (Creative Commons, domaine public). Toute publication d'un remix d'œuvre protégée nécessite l'accord des ayants droit.
