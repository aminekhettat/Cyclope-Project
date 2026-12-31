# 109 · Reprise du routage sur quatre couches

**Base de travail incomplète. Ne pas fabriquer.** Le [projet KiCad](KiCad/Quatre/Principal.kicad_pro) respecte les [deux contraintes du lot 108](../108-contraintes/README.md). L’[ERC](erc.rpt) ne relève aucune erreur et la parité est conservée. Le [DRC](drc.rpt) relève 101 liaisons manquantes et 150 vias raccordés sur une seule couche ou non connectés. Voir la [liste par réseau](reprise.csv). Le rapport est volontairement conservé pour démarrer la reprise.

|Couche|Fonction actuelle|
|---|---|
|F.Cu|Placement, pistes et remplissage GND de la face avant|
|In1.Cu|Référence de masse sans piste signal|
|In2.Cu|Couloir BAT prioritaire, VIO, V33 et premières pistes signal|
|B.Cu|Placement, pistes et remplissage GND de la face arrière|

Les 164 empreintes et l’ESP32-S3 sont conservés. [Contrôle des formats et du nombre de couches](contraintes.txt) sur la principale, le verrou 90, les touches 21 et les sondes 67. Les cartes historiques à plus de quatre couches sont exclues des solutions candidates. La reprise utilise le placement et les pistes externes de 107. L’épaisseur de 1 mm est provisoire. L’empilage à huit couches et ses calculs d’impédance ont été retirés de la définition de cette carte. Sélectionner une construction à quatre couches du [calculateur JLCPCB](https://jlcpcb.com/pcb-impedance-calculator) avant dimensionnement définitif.

## Premier résultat électrique

Le transfert des pistes internes sans réservation de BAT interrompait le trajet entre le connecteur du pack et le chargeur. Le générateur libère le couloir en retirant de In2 les pistes des réseaux qui s’en approchent à moins de 0,24 mm. Les deux vias BAT sont reliés sur le cuivre rempli. Le [calcul de résistance](plans.csv) estime 24,65 mΩ de cuivre seul à 18 µm et 20 °C avec une maille de 25 µm, contre 24,99 mΩ à 50 µm.

Le [banc LTspice](bat109.cir) ajoute deux fûts supposés de 1 mm de long, diamètre 0,15 mm, métallisation de 18 µm. Les [72 simulations](bat109.csv) explorent deux maillages, deux températures de cuivre, deux épaisseurs avec trois facteurs de variation et trois courants imposés. À 1,5 A la chute entre les deux extrémités modélisées varie de 36,9 à 73,7 mV. Hors pistes externes, retour de masse, connectique et résistance interne du pack. Le [contrôle analytique](bilan.py) recalcule la chute en régime établi. Cette simulation porte uniquement sur BAT.

## Ordre de reprise

1. Rétablir les 15 liaisons de V33 et les deux de VIO en préservant les trajets de retour, puis vérifier les chutes de tension.
2. Restaurer les sécurités et commandes de charge, les signaux caméra et USB avec leurs références de masse. Ne pas réutiliser les anciens résultats de propagation.
3. Vérifier les vias, les dégagements de l’antenne et les perçages en pastille. Exiger zéro liaison ouverte et un DRC complet sans violation avant de proposer la fabrication.

Le script `bash verifier.sh` reconstruit ce jalon avec KiCad 9, Python, NumPy, SciPy et Shapely. Les échecs de routage sont recensés et vérifiés séparément de la conformité aux deux contraintes. Rejouer bat109.cir sous LTspice 26.2.1 en mode batch puis `python3 bilan.py >bilan.txt` pour actualiser les résultats.
