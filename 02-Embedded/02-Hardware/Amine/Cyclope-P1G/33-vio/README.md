# F3 et F9 · Distribution logique caméra et sortie PCLK

**Poursuivre avec [reserve](KiCad/reserve/Principal.kicad_pro).** La carte n’est pas fabricable. Sur ses 80 connexions ouvertes figurent l’alimentation analogique AVDD, CMCLK, MCLK_ESP et l’entrée USB. Ne pas brancher le capteur.

## Démonstration sous KiCad 9.0.8

Le [lot 32](../32-interne/README.md) laisse dix liaisons VIO ouvertes sur dense. Le plan proposé dessert les 15 plages VIO par neuf vias sur In3 à gauche de X = 98 mm. La batterie garde la priorité dans son couloir. Réserver cette partie de couche évite de découper VIO avec les pistes. Router PCLK avant la paire USB libère la sortie de U4.12. La piste PCLK atteint U302.2 en 4,389 mm avec un via.

|Essai|Modification par rapport à la base commune ci-dessus|Vias|GND ouvert|VIO ouvert|Total ouvert|
|---|---|---:|---:|---:|---:|
|[temoin](KiCad/temoin/Principal.kicad_pro)|Placement précédent|187|1|0|81|
|[reserve](KiCad/reserve/Principal.kicad_pro)|R307, R308, R311, R314 déplacées de 0,18 mm vers +X|193|0|0|80|

Les deux schémas passent ERC. DRC signale zéro erreur géométrique et zéro divergence de parité. Les connexions ouvertes sont comptées séparément. Consulter les [réseaux](reseaux.csv), [vias](vias.csv) et rapports portant le nom des variantes. La continuité de la masse ne démontre pas son efficacité en haute fréquence. Il reste à vérifier le retour associé au via de PCLK.

## Interpréter les simulations

- [Calcul résistif](cuivre.csv) de U202.5 à J2.11 sur les zones réellement remplies. Deux accès de largeur 0,18 mm totalisent 1,836 mm, avec deux fûts de via. Les hypothèses de cuivre du [lot 31](../31-batterie/README.md) donnent 10,191 mΩ à 20 °C pour reserve au pas de 50 µm et 10,256 mΩ à 100 µm. La solution discrète ignore les résistances de contact et du retour de masse.
- [96 simulations VIO](vio33.csv). À 140 mA, la chute résistive maximale entre les deux points vaut 2,274 mV sur reserve. Le minimum dynamique au connecteur atteint 1,724 V dans l’enveloppe testée. L’écart vient aussi du modèle source à 1,782 V avec 0,15 Ω, de C204 ramené à 1,1 µF et de l’inductance supposée de 1 à 8 nH. Les fronts vont de 20 ns à 1 µs. La charge totale est concentrée à J2, sans capacité ajoutée dans le module. Mesurer simultanément la sortie U202 et J2 avec charge fictive avant comparaison aux limites du module. Le banc ne représente ni la boucle réelle du LDO ni la séquence des rails.
- [72 simulations USB](usb33.csv). Le modèle de ligne du lot 32 donne sur reserve un écart maximal de 27,68 ps en sens A et 58,95 ps en sens B. Le pire écart précédent était de 47,24 ps. La priorité PCLK allonge notamment DM de 6,73 à 9,35 mm entre U4 et R20. Reprendre le couplage et la symétrie de la paire avant tout gel. Voir les [chemins](chemins.csv).

## Reproduire

Reprendre les dépendances des lots 30 à 32. Lancer `bash rejouer.sh /tmp/test33a temoin` puis `bash rejouer.sh /tmp/test33b reserve` dans deux destinations neuves. Pour inspecter les zones de masse sans via local, lancer `python3 ilots.py /tmp/test33b`. Il s’agit d’un repérage géométrique, une piste peut fournir une liaison ailleurs. Le DRC après remplissage tranche. Sur une copie neuve sans dossier KiCad existant, `bash enregistrer.sh /tmp/test33b reserve` recopie le projet et relance les contrôles. Faire de même avec temoin.

Sur les deux cartes archivées, lancer `python3 mesurer.py` puis `python3 cuivre.py`. Simuler usb33.cir et vio33.cir en batch sous LTspice 26.2.1, puis lancer `python3 simulations.py`. Les fichiers .txt conservent les segments proposés. Aucune modification du schéma ou de la nomenclature.
