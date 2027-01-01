# Rejouer H75

Dans une copie du dossier Amine, se placer dans Cyclope-P1H/75-pcba. Prévoir Python avec pcbnew et kicad-cli 9.0.8, bibliothèques d’empreintes KiCad, NumPy, SciPy, Shapely 2, GdkPixbuf et son lecteur SVG, Blender 5.0.1. Les scripts lisent les originaux et écrivent dans H75 ou des dossiers temporaires. Le script Blender ouvre le témoin H74 et sauvegarde uniquement le fichier de variante dans H75.

```bash
set -e
export OPENBLAS_NUM_THREADS=1
for action in kcontrole cuivre recouper pochoir projection budget flexion colonne
do
  python3 -B "$action.py"
done
blender -b --factory-startup --disable-autoexec ../74-masse/X55-M50.blend --python-exit-code 1 -P cao.py
python3 -B verifier.py
```

Le contrôle KiCad porte sur P1E. Il recherche explicitement les dix broches non connectées du PMIC, et exige zéro erreur de DRC, de connexion et de parité du témoin. Une variation exige une analyse. Le support de pochoir utilise les empreintes des copies KiCad H28 à H68 et du témoin. Les ouvertures des deux faces y sont regroupées par face d’origine de chaque empreinte. Seule leur somme concerne la projection. L’analyse Gerber se limite aux flashes rectangulaires et rectangulaires arrondis sans rotation résiduelle des fichiers produits par ce banc.

Le contrôle de flexion utilise l’influence à une charge unitaire sur une poutre simplement appuyée. L’appui central travaille en compression seule. La déformée libre au centre diminuée du jeu, divisée par la somme des souplesses de poutre et de colonne, donne la réaction si elle est positive. Le cas rigide impose le déplacement nul. Le calcul de flambement utilise des éléments de poutre d’Euler-Bernoulli sous effort axial unitaire, avec contrôle du premier mode par la formule d’Euler pour la section constante puis comparaison de deux maillages.

Pour actualiser les deux relevés publics, conserver les CSV datés, puis dans une autre copie avec accès réseau et requests, exécuter les commandes suivantes. Le nom de code, le MPN et les champs de poids doivent rester contrôlés avant comparaison. Ne pas remplacer une fiche manquante par un article voisin.

```bash
cache=$(mktemp -d)
python3 -B relever.py "$cache/lcsc"
python3 -B budget.py
python3 -B catalogue.py "$cache/jlc"
python3 -B verifier.py
```
