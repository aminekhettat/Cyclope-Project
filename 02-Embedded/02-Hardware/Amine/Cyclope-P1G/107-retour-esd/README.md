# 107 · Retour de la protection USB D− vers la masse

**Retenir pour comparaison sur banc la carte 107 avec le verrou 90.** Un via de masse au bout de la piste existante réduit la résistance de surface et le rebond calculé. La proximité de la commande de charge impose un contrôle de susceptibilité. La conformité IEC du produit reste à démontrer.

[Projet KiCad](KiCad/Retour/Principal.kicad_pro) · [Témoin 90](../90-fronts/KiCad/Marge/Principal.kicad_pro) · [Assemblage mécanique inchangé](../95-faisceau/Banc90.blend) · [Synthèse](bilan.txt)

![Retour de D2 et piste CE_N à la même échelle](zoom.svg)

## Vérification de l’implantation

Le centre de D2.2 en face arrière se projette sur la plage VBUS de C101 en face avant. Un perçage à cet endroit relierait deux réseaux distincts. La descente ajoutée à X = 114,100 mm et Y = 69,350 mm occupe l’extrémité de la piste existante et reste hors pastille. Les 164 empreintes et les pistes de la carte 90 sont conservées. Les [contrôles](controle.txt) relisent les deux PCB et comptent 324 vias au lieu de 323. Les quatre ancrages métallisés S1 du blindage sont sur GND avec du cuivre de masse aux centres des ancrages sur In1 et In6. Cela ne mesure pas leur impédance à haute fréquence.

Le trou de 0,15 mm dans un diamètre de 0,30 mm et les 0,328 mm entre bords de perçage les plus proches respectent les valeurs de [JLCPCB pour les vias multicouches](https://jlcpcb.com/capabilities/pcb-capabilities). Le petit perçage peut entraîner un supplément. Les vias en pastille déjà présents ailleurs sur la carte nécessitent toujours le procédé de remplissage prévu. La [distance minimale hors zones](distances.csv) du cuivre du nouveau via à un autre réseau vaut 0,164 mm sur In5 face à CE_N. [ERC](erc.rpt) et [DRC avec parité](drc.rpt) sans violation. La validation de fabrication de la carte complète reste nécessaire.

## De la géométrie à la simulation

Le [maillage de la face arrière](surface.csv) reprend le modèle du lot 52. Il impose les fûts à la même tension dans une fenêtre de 4 mm autour de D2.2, une injection de rayon 75 µm et 35 µm de cuivre. Il exclut les autres couches, la résistance du fût et les effets de peau. À 10 µm de maille, le trajet jusqu’au premier fût passe de 0,771 à 0,636 mm et la résistance de 0,923 à 0,481 mΩ. La maille de 15 µm donne respectivement 0,928 et 0,482 mΩ.

|Essai LTspice|Témoin 90|Variante 107|
|---|---:|---:|
|[Pic positif maximal sur la branche](retour107.csv)|24,88 V|24,29 V|
|Pic négatif maximal en valeur absolue|17,88 V|17,29 V|
|Rebond maximal du retour|13,09 V|12,35 V|
|[Sorties de plage logique de CE_N à 300 fF](commande107.csv)|0 sur 16|0 sur 16|
|Sorties de plage logique de CE_N à 1 pF|6 sur 16|6 sur 16|

Le premier banc applique à D− des impulsions synthétiques de 1 et 5 A dans les deux sens. La loi simplifiée de la [TPD1E05U06](https://www.ti.com/lit/ds/symlink/tpd1e05u06.pdf) est reprise du lot 58. L’inductance de surface est supposée proportionnelle au trajet avec 0,3 ou 0,7 nH/mm plus 0,4 ou 1,2 nH de retour commun. Les 32 paires donnent une réduction de 0,021 à 0,593 V sur la branche. Cette grandeur locale ne représente pas la tension mesurée à la broche de l’ESP32.

Le second banc suppose une capacité entre le retour et CE_N de 20 fF à 1 pF, sans écrêtage interne de CE_N. Les capacités sont imposées aux deux variantes et ne sont pas extraites du PCB. Les rappels de 10 kΩ et 5,1 kΩ sont sur SYS à 3,2 V. Le [BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf) spécifie un niveau haut à partir de 1,4 V et bas jusqu’à 0,4 V. À 1 pF, le minimum haut tombe à 0,66 V et le maximum bas atteint 1,01 V sur 107. Un passage dans la zone indéterminée ne démontre pas à lui seul un changement de charge. La décharge sur le blindage complet, l’inductance mutuelle et la réponse du chargeur restent à caractériser.

## Contrôle de système

Les risques [ES1 et ES4](../02-esd/AMDEC-ESD.csv) et [IN60](../20-reception/AMDEC.csv) restent ouverts. Appliquer le protocole de laboratoire de l’[IEC 61000-4-2:2025](https://webstore.iec.ch/en/publication/68954) au produit fermé. Consigner les niveaux et critères fonctionnels retenus pour le produit, le certificat de calibration, les polarités, points accessibles, décharges indirectes et orientations du câble. Aucune équivalence entre une impulsion du modèle et un niveau IEC n’est revendiquée.

Sur émulateur limité, comparer 90 et 107 avec charge interdite, charge autorisée et produit éteint. Observer CE_N par rapport à la masse locale de U101, le courant batterie, SYS, RUN_EN et l’état du flux. Contrôler ensuite les fuites, la communication USB et l’arrêt autonome. Documenter tout redémarrage, charge indue ou perte de service. Ne déclarer la clôture qu’après les essais traçables du produit final.

Depuis ce dossier, lancer `bash verifier.sh` avec KiCad 9, pcbnew, NumPy, SciPy et Shapely. Le script régénère le PCB, le plan et les circuits puis lit les journaux fournis. Pour renouveler les simulations, exécuter les deux .cir avec LTspice 26.2.1 en mode batch et relancer `python3 bilan.py >bilan.txt`.
