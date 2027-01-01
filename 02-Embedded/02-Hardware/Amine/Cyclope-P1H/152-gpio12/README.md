# Cyclope GEN3 · H152 · Essai de routage GPIO12

**Étude sur copie. Fabrication et mise sous tension bloquées.** [H150](../150-v33/README.md) reste la référence. H151 reste un témoin. Aucune modification du schéma ou du placement demandée pour cet essai.

GPIO12 atteint U110.3 par In2. La carte compte 316 vias et 2 392,86 mm de pistes. Il reste [deux liaisons](Ouverts.csv), D9.1 vers U1.1 pour CHGLED et R23.1 vers U1.28 pour VRTC.

| Vérification | Résultat |
|---|---|
| [ERC](erc.rpt) et parité | 0 erreur, 0 avertissement, aucun écart de parité |
| [DRC de référence](drc.rpt) à 0,13 / 0,15 mm | 27 écarts de largeur, 42 de jeu et 2 liaisons ouvertes |
| [DRC expérimental](essai/drc.rpt) | 0 violation géométrique et 2 liaisons ouvertes |
| [Plans](Plans.csv) à 0,30 mm | GND 68/68 et V33 22/28 vias proches de la zone principale, comme H150 |

Le projet KiCad conserve les règles de référence. Pour reproduire le second contrôle, copier KiCad dans un dossier temporaire, y copier les deux fichiers Cyclope.kicad_pro et Cyclope.kicad_dru de essai, puis y exécuter `kicad-cli pcb drc --schematic-parity --all-track-errors -o drc.rpt Cyclope.kicad_pcb`. Les règles expérimentales autorisent 0,11 mm sur In2 pour SDA, EN_CORE, GPIO13, GPIO12 et ESP_EN et 0,10 mm entre voisins successifs de cette liste. Elles couvrent ces réseaux sur cette couche entière. Vérifier la localisation des écarts, le couplage, la résistance du plan et la faisabilité fabricant avant toute adoption.

Seuls le projet, les deux DRC, l’ERC, les pistes, les ouvertures et les plans décrivent cette passe. Les autres analyses et outils hérités de H150 restent à actualiser. La [BOM H150](../150-v33/BOM.csv) et les [68 risques ouverts](../150-v33/AMDEC.csv) restent la base de travail. La continuité de GPIO12 ne suffit pas à valider le démarrage.
