# F6, F7 et F8 · Éviter la permutation des faisceaux

**Décision pour le prochain banc** — utiliser les [touches Limite](../21-humidite/KiCad/Limite/Touches.kicad_pro) et le [verrou à contacts décalés](KiCad/Protege.kicad_pro). Conserver le rappel au récepteur du lot 18. Les valeurs de Flanc100 et les 54 références du lot 21 restent inchangées. Ce montage nécessite deux faisceaux préparés sur des cassettes distinctes. Les fils libres restent intervertibles.

![Principe de montage, touches à gauche et verrou à droite](gabarit.png)

[Outillage Blender](Gabarit.blend) · [Volumes dans la coque](Cyclope-Verrou.blend) · [Plages extraites de KiCad](plages.csv) · [Fiche de contrôle vierge](modele-controle.csv)

## Risque IN5

Sur l’ancien montage, deux rubans de six fils au même pas de 1,12 mm pouvaient être confondus. En plaçant l’arrivée destinée au verrou sur la carte des touches, SYS atteint PB. L’appui ferme alors un trajet par la résistance de 68 Ω. Dans le sens opposé, SYS peut rencontrer directement la masse. Le modèle LTspice balaie 90 cas à 3,2 et 4,4 V, trois résistances de source et trois de liaison. Les [résultats](erreur.csv) bornent uniquement ce chemin dans le modèle choisi.

|Situation|Pire courant simulé|Conséquence|
|---|---:|---|
|Charge témoin de 2,8 kΩ|1,57 mA|Charge arbitraire pour vérifier le calcul|
|Permutation sans appui|Moins de 1 µA|Une mesure au repos seule pourrait accepter l’erreur|
|Permutation avec appui|64 mA|278 mW dans la [résistance de 62,5 mW](https://jlcpcb.com/partdetail/C25131)|
|Permutation retournée|6,29 A|Modèle de source résistive sans protection dynamique, valeur à ne pas reproduire sur cellule|

La cinquième situation applique une fuite de 100 Ω. Aucun de ces calculs ne représente les autres broches ou les protections réelles du pack. Écarter l’erreur avant mise sous tension.

## Outillage et contrôle

Sur la platine du verrou, le contact SYS est décalé de 1,12 mm vers le bord inférieur du repère de coordonnées et ARM de 2,24 mm en sens opposé. Le via SYS et les liaisons locales sont repris. DRC, ERC et parité passent. Les deux interfaces gardent six fils. Le gabarit représente les extrémités de cartes en coupe, sans leurs composants. Les deux cassettes ont le même encombrement extérieur pour que même le plus petit faisceau rencontre les pions de l’autre gabarit.

Les pions de diamètre nominal 1 mm utilisent des alésages de 1,14 mm. Avec ±0,02 mm sur chaque diamètre, le jeu radial maximal vaut 0,09 mm. Une erreur radiale de position de 0,02 mm sur chaque pièce donne une enveloppe de 0,13 mm. Pour chaque présentation, le calcul cherche la permutation des trois trous et la translation qui minimisent le plus grand écart sur un axe. À orientation longitudinale imposée, les six montages incorrects exigent au moins 1,70 mm contre zéro au nominal pour les deux montages corrects. La différence de 3,48 mm entre longueurs de côtés des triangles exclut également la permutation des deux cassettes rigides par rotation dans le plan. Vérifier la butée et les guides en fabrication. Forcer ou retirer une cassette annule cette protection.

Sur [48 hypothèses de placement](tolerances.csv), 15 autorisent un débordement du fil. Limiter l’erreur de position du PCB à 0,03 mm, le décalage total du peigne à 0,09 mm, le jeu du conducteur à 0,04 mm, sa largeur à 0,24 mm et l’angle à 0,5°. Ces critères à vérifier sous microscope donnent une marge latérale minimale de 0,059 mm sur la partie droite de la plage. La seule présence des pions ne garantit pas cette précision.

1. Copier la fiche de contrôle par paire de faisceaux. Vérifier le sens et l’identité de chaque cassette, ainsi que l’assise complète. Essayer les six présentations interdites sur maquettes hors tension.
2. Sur chaque faisceau isolé des cartes, tester individuellement chaque conducteur depuis l’autre extrémité et vérifier son isolement envers chacun des cinq autres. Les trois masses des touches ne sont plus distinguables après soudage. Le calcul exhaustif des [permutations](permutations.csv) couvre 719 erreurs par câble pour un banc idéal à six voies indépendantes. Les courts-circuits et les ruptures nécessitent aussi le contrôle physique.
3. Vérifier les soudures et le détrompage des extrémités côté carte principale, encore à concevoir. Contrôler la retenue, l’isolation et la résistance après flexions et vibrations. IN5 reste ouvert.

## Reproduction

Exécuter python3 verrou.py avec pcbnew 9. Lancer LTspice sur erreur24.cir puis python3 analyser.py et python3 positions.py. Les fichiers de sorties de base sont régénérés, y compris le modèle de fiche vierge.

```sh
blender -b --factory-startup --python-exit-code 1 -P gabarit.py
blender -b ../14-commandes/Cyclope-Commandes.blend --python-exit-code 1 -P produit.py -P ../07-usb/contacts.py
```
