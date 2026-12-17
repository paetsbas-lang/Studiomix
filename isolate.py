#!/usr/bin/env python3
"""
isolate.py — Isoler ou supprimer les voix avec l'IA (Demucs, 100 % local et gratuit).

Installation :
    pip install demucs

Exemples :
    python isolate.py chanson.mp3
        -> 4 pistes : vocals.wav, drums.wav, bass.wav, other.wav

    python isolate.py chanson.mp3 --two-stems
        -> 2 pistes : vocals.wav (voix seule) et no_vocals.wav (instrumental,
           la voix est SUPPRIMÉE)

    python isolate.py chanson.mp3 --keep vocals no_vocals --cleanup
        -> ne conserve que la voix et l'instrumental, supprime le reste

Ensuite, importez les fichiers obtenus (dans separated/htdemucs/<nom>/) dans
l'application AudioMix Studio pour les mixer, les déplacer et les exporter.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Isoler ou supprimer les voix d'un fichier audio avec l'IA (Demucs)."
    )
    ap.add_argument("audio", help="fichier audio source (mp3, wav, flac, m4a...)")
    ap.add_argument("--two-stems", action="store_true",
                    help="sortie en 2 pistes : vocals (voix) + no_vocals (instrumental, sans voix)")
    ap.add_argument("--model", default="htdemucs",
                    help="modèle Demucs à utiliser (défaut : htdemucs ; alternative plus précise : htdemucs_ft)")
    ap.add_argument("--out", default="separated", help="dossier de sortie (défaut : separated)")
    ap.add_argument("--keep", nargs="+", metavar="STEM",
                    help="stems à conserver (vocals drums bass other no_vocals) ; les autres sont supprimés")
    args = ap.parse_args()

    src = Path(args.audio)
    if not src.exists():
        sys.exit(f"Erreur : fichier introuvable : {src}")

    cmd = ["demucs", "-n", args.model, "-o", args.out]
    if args.two_stems:
        cmd.append("--two-stems=vocals")
    cmd.append(str(src))

    print("Traitement en cours (peut prendre quelques minutes)...")
    print("Commande :", " ".join(cmd))
    try:
        subprocess.run(cmd, check=True)
    except FileNotFoundError:
        sys.exit("Erreur : demucs n'est pas installé. Lancez :  pip install demucs")
    except subprocess.CalledProcessError as e:
        sys.exit(f"Erreur : demucs a échoué (code {e.returncode}).")

    out_dir = Path(args.out) / args.model / src.stem
    if args.keep:
        keep = set(args.keep)
        for f in out_dir.iterdir():
            if f.is_file() and f.stem not in keep:
                f.unlink()
                print("Supprimé :", f.name)

    print(f"\n✅ Terminé. Pistes disponibles dans : {out_dir}")
    print("Ouvrez ensuite AudioMix Studio et importez ces fichiers pour les mixer.")


if __name__ == "__main__":
    main()
