# 111 · Commandes et arrêt

**Routage partiel, fabrication interdite.** Le [projet KiCad](KiCad/Quatre/Principal.kicad_pro) conserve les composants, l’ESP32-S3, les quatre couches et tous les perçages du [lot 110](../110-distribution/README.md). Les [formats contrôlés](contraintes.txt) restent conformes.

## Raccordements

Le [calcul des îlots](extraire.py) regroupe les éléments en contact par réseau et vérifie leur nombre avec le relevé précédent. Le [routeur](faces.cpp) cherche ensuite des chemins sur une grille de 50 µm, sans ajouter de via. Il réserve In1 à la masse et limite les ajouts sur In2 à INH, RUN_EN et STOP, hors du couloir BAT. Les deux premiers essais de liaison longue vers J4 isolaient des portions de V33. Ces chemins sont écartés. La configuration conservée ajoute [94 segments de 100 µm](ajouts.txt) sur [16 réseaux](longueurs.csv).

Le [contrôle électrique](erc.rpt) ne signale aucune violation. Le [DRC](drc.rpt) indique 69 liaisons ouvertes contre 90 et 123 vias à reprendre contre 150, sans autre violation ni écart de parité. STOP, ISET et BLOCK sont continus. **L’arrêt complet reste indisponible** car MR_N est ouvert. Il manque aussi une liaison sur chacun des réseaux INH et RUN_EN entre les groupes locaux et le connecteur du verrou. Voir le [tableau de reprise](reprise.csv).

## Vérification électrique

- [128 essais sur le cuivre ajouté](pistes111.csv). Pour chaque réseau, la somme des segments ajoutés est placée en série sous 5 mA. À 15,2 ou 35 µm de cuivre, 20 ou 70 °C et 0,1 ou 0,3 pF/mm supposés, la chute maximale atteint 0,976 mV en arrondissant par excès. La capacité ajoutée estimée atteint 4,32 pF. Cette enveloppe ne modélise ni la diaphonie ni le fonctionnement des circuits encore ouverts.
- [72 essais V33](rail111.csv). Entre les mêmes vias que précédemment, à 600 mA, la chute simulée passe de 21,93 à 30,25 mV au maximum. La résistance du plan seul à 18 µm et 20 °C passe de 18,26 à 25,78 mΩ à maille de 40 µm. Il faut élargir le passage du courant avant de retenir cette implantation. Les résultats BAT et VIO sont inchangés aux deux [maillages](plans.csv).
- [384 essais STOP](stop111.csv). Le modèle du [lot 43](../43-rappels/README.md) utilise ici 15,94 mm de piste, R402 de 680 Ω à ±1 % et un retour MR_N fictif de 20 mm. La charge de grille est représentée par une capacité et Q401 par un interrupteur à seuil. À 3 V avec 50 Ω de résistance de sortie, la grille atteint au moins 2,79 V sans défaut et les 32 cas passent les quatre contrôles. Avec 200 Ω, elle descend à 2,31 V et 16 commandes sur 32 échouent. Une coupure du retour empêche les 32 arrêts à 50 Ω. Une ouverture de R402 empêche les 32 libérations. Conserver les risques ouverts et contrôler sur banc les tensions de grille et MR_N, à chaud et à froid.

## Reproduction

Lancer `bash verifier.sh` avec KiCad 9, pcbnew, g++, NumPy, SciPy et Shapely. Le script compare le DRC au jalon incomplet. Pour refaire les simulations, exécuter les trois fichiers .cir sous LTspice en mode batch puis `python3 bilan.py >bilan.txt`. Le [bilan](bilan.txt) distingue le niveau de repos, la commande, la libération et le branchement USB, avec des seuils exploratoires de 30 % et 70 % du rail.
