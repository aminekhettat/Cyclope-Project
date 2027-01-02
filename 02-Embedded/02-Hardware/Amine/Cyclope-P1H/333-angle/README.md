# H333 · Entrée du décrochement de carte

[Décision de revue et rapports JLCPCB](Jalon-JLCPCB.md)

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

La copie repart de H332. Le via RUN et le via ESP_EN passent à 0,45 mm avec perçage maintenu à 0,20 mm. La remontée des signaux de commande sur In2 libère le passage entre la dernière pastille du WROOM et le décrochement du bord. Le retour In1 reste réservé à la masse.

Le contrôle historique conserve les quatre rapports et affiche un blocage lorsque le profil PCBWay comporte des écarts. Le contrôle complémentaire du [jalon JLCPCB](jalon.py) vérifie séparément le résultat de la cible demandée et exige la présence des quatre rapports, leur intégrité et la cohérence du projet. Les écarts PCBWay restent comptabilisés pour le comparatif.

## Résultat

**[Jalon JLCPCB atteint](Jalon-JLCPCB.md)**. Les deux derniers vias sont corrigés. ERC, DRC projet, DRC JLCPCB, ouvertures et parité sont à zéro. PCBWay reste à 131 écarts. La fabrication reste bloquée.

- [Comparaison à H227](Comparaison.txt) sur quatre couches, épaisseur de 1 mm, 166 références, aucune différence d’affectation des pastilles. Le nombre de vias reste de 318 dont 223 de 0,50 mm et 95 de 0,45 mm avec perçages de 0,20 mm. La largeur minimale des pistes passe de 0,11 à 0,13 mm.
- [Raccordements par couche depuis H319](CouchesVias.csv) et [recouvrements depuis H332](Recouvrements.txt). Les 886 paires de segments et vias précédentes sont retrouvées. La découpe de ARM38 remplace une jonction par trois coudes de 135° dans le [contrôle des axes](Coudes.csv). Les 71 contacts périphériques de moins de 80 µm conservent un chemin dans le cuivre local érodé de 40 µm par côté. Ce test ne qualifie pas les tolérances de production.
- [Plans et longueurs](Longueurs.csv). In1 garde une seule composante de masse, de 859,385 à 834,401 mm². V33 sur In2 reste en deux composantes, de 393,575 à 361,575 mm². Les cumuls de segments USB_DM et USB_DP passent respectivement de 39,982 et 39,751 mm à 40,816 et 40,335 mm. L’écart de cumul augmente de 0,231 à 0,481 mm. Il faut encore distinguer les branches du connecteur et le délai réel entre extrémités.
