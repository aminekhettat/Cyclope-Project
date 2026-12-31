# Reproduire H71

Travailler dans une copie locale du dossier Amine, depuis Cyclope-P1H/71-esp32-s3. Les commandes régénèrent les tableaux. Conserver les journaux fournis pour comparaison.

## Vérification hors ligne

Avec Python 3 sans optimisation, relire les journaux de mesures LTspice et comparer les résultats aux critères de l’étude.

```bash
set -e
python3 -B controle.py
python3 -B radio.py
python3 -B thermique.py lire
python3 -B controle_final.py
```

Pour recalculer les transitoires et balayages, générer d’abord le réseau thermique avec `python3 -B thermique.py`. Dans un dossier de travail distinct, lancer LTspice 26.2.1 en mode batch avec `-b` pour chacun des fichiers alimH71.cir, radioH71.cir et contactH71.cir. Conserver les traces brutes en privé. Vérifier la fin de chaque calcul et ramener les trois journaux en UTF-8 sous leurs noms d’origine avant la relecture. Le premier calcul d’alimentation a livré ses mesures malgré une fin de processus anormale. Une campagne de qualification doit aussi obtenir une sortie normale.

## Sources et géométrie

Prévoir curl, pdftotext, Python avec pcbnew, Shapely et NumPy, KiCad CLI et Blender. Définir CAO comme le répertoire parent des dossiers Cyclope-P1 et Cyclope-RFQ contenant les deux scènes d’origine. Un écart de somme de contrôle demande une revue de version.

```bash
here=$PWD
scratch=$(mktemp -d)
bash sources.sh "$scratch"
(cd "$scratch" && sha256sum -c "$here/sources.sha256")
python3 -B partitions.py "$scratch/gen_esp32part.py" > tables.txt
python3 -B broches.py "$scratch"
bash cao.sh "${CAO:?répertoire des scènes}"
python3 -B contour.py
python3 -B kicad.py
```

Le contrôle KiCad porte sur un gabarit volontairement non routé. Deux infractions au bord doivent apparaître dans le témoin et disparaître après recul. Pour une nouvelle cotation datée, lancer séparément `python3 -B catalogue.py "$scratch/jlc"` dans la copie. Le stock varie.

## Compilation facultative sans carte

Utiliser le dépôt Git disposant du commit ESP32 756007d9e6e87e9ba475547e8f61445663f08558, Arduino CLI, le cœur esp32 4.0.0 et esptool 5.3.1. Le ZIP matériel seul ne contient pas les sources du firmware. Définir ARDUINO_DIRECTORIES_DATA sur le dossier de données Arduino. Conserver en privé les images, les journaux et les fichiers extraits qui peuvent contenir des identifiants.

```bash
bash compiler.sh
# Affecter à out le répertoire privé affiché par compiler.sh.
python3 -B image.py "${out:?répertoire de compilation}"
python3 -B assemblage.py "$out" "$ARDUINO_DIRECTORIES_DATA/packages/esp32"
python3 -B controle_final.py
```

Aucune écriture sur la cible. La vérification des tailles ne prouve ni le démarrage ni le retour à l’image précédente après une mise à jour interrompue.
