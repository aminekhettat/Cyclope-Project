# 110 · Distribution sur quatre couches

**Étude de routage, fabrication interdite.** Le [projet KiCad](KiCad/Quatre/Principal.kicad_pro) conserve l’ESP32-S3, les deux faces externes et la masse In1 du [lot 109](../109-quatre-couches/README.md). Les [quatre types de cartes](contraintes.txt) passent le contrôle des couches et formats. Aucune substitution de composant.

## Où passe le courant ?

Sur In2, le plan BAT garde son couloir. Pour laisser le 3,3 V atteindre le module ESP32, V33 s’étend désormais à gauche avec une isolation de zone de 0,125 mm et une largeur minimale de remplissage de 0,125 mm. Le 1,8 V VIO relie neuf vias par des pistes de 0,18 mm. Le [calcul de chemin](reseau.py) suit une grille de 50 µm à huit directions et contourne les perçages, le couloir BAT et la zone interdite de l’antenne.

L’[ERC](erc.rpt) est vierge et le [DRC](drc.rpt) ne relève aucun écart de parité. Les 17 liaisons manquantes de V33 et VIO sont rétablies. Six autres doivent être reprises pour libérer le passage, une sur BTN3, deux sur LED_CMD, deux sur SIO_D et une supplémentaire sur USB500. **90 liaisons restent ouvertes et 150 vias restent sans raccordement complet.** Voir le [détail par réseau](reprise.csv). En particulier, LED_CMD porte la surveillance du fonctionnement. Aucun essai sous tension sur cette carte.

## Chutes de tension entre vias

Le [calcul de résistance](cuivre.py) transforme chaque remplissage ou ensemble de pistes en réseau de carrés conducteurs. Deux maillages par trajet donnent les [résistances du cuivre seul](plans.csv). Les 216 cas LTspice ajoutent deux fûts de 1 mm, métallisation supposée de 18 µm. Les six perçages contrôlés dans KiCad font 0,20 mm. La valeur de 0,15 mm du banc 109 surestimait la résistance des fûts. Le plan BAT garde le même nombre de carrés aux deux résolutions.

|Trajet In2|Courant imposé le plus fort|Chute simulée à 280 µs|Perte maximale|
|---|---:|---:|---:|
|[BAT](bat110.csv)|1,5 A|35,4 à 71,9 mV|107,8 mW|
|[V33](v33110.csv)|600 mA|11,0 à 21,9 mV|13,2 mW|
|[VIO](vio110.csv)|100 mA|12,5 à 27,1 mV|2,7 mW|

Chaque banc explore trois courants, deux maillages, 20 et 70 °C et des épaisseurs de 15,2 et 18 µm multipliées par 0,8, 1 et 1,2. Ces bornes servent à tester la sensibilité. La source est idéale et la capacité de 12 µF est illustrative. Le courant entier est appliqué à une destination à la fois. Les contacts du calcul sont des disques idéaux de rayon 0,15 mm. Les pistes externes, les autres charges, les retours, la régulation et les inductances sont exclus. Recalculer après chaque changement du plan et vérifier les tensions aux broches sous charge réelle.

## Reproduction

Exécuter `bash verifier.sh` avec KiCad 9, pcbnew, NumPy, SciPy et Shapely. Ce contrôle vérifie que les défauts restants correspondent au jalon. Pour renouveler les simulations, exécuter les trois fichiers .cir avec LTspice en mode batch puis `python3 bilan.py >bilan.txt`. Le [bilan](bilan.txt) compare les mesures à la loi d’Ohm avec une tolérance de 10 µV.
