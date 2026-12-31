# F6 et F9 · Empilage 1080, paire USB et passage de fiche

**Choix de travail pour essais électriques.** Retenir JLC08101H-1080 avec un jeu nominal de 145 µm entre pistes de 100 µm sur la section rapprochée de L6. Conserver le boîtier initial pour une fiche maîtrisée de 12,8 × 6,6 mm et un retrait de surmoulage de 0,7 mm ou plus. La variante mécanique élargie reste une option pour une fiche de 14 × 7 mm. Aucun changement de composant.

[KiCad 62](KiCad/Marge/Principal.kicad_pro) · [Blender témoin](Cyclope-1080.blend) · [Blender avec dégagement](Cyclope-Passage.blend) · [Comparaison mécanique](jeux.csv) · [Nomenclature](ensemble.csv)

## 1. Choisir le jeu de la paire

Le [lot 61](../61-empilage/README.md) explique la méthode de calcul et les [cinq empilages relevés](../61-empilage/fabricant.csv) dans le [calculateur JLCPCB](https://jlcpcb.com/pcb-impedance-calculator). Le 1080 place la masse de L7 à 100 µm de la paire et le cuivre de L5 à 202,8 µm. Ce dernier comporte deux zones d’alimentation et des ouvertures. La distance supérieure accrue réduit l’influence de leur alternance. Le calcul du stratifié hors masque donne 1,0196 mm. Les chemins de vias sont estimés depuis la face avant à 0,8128 mm et depuis le dos à 0,2068 mm jusqu’au milieu du cuivre L6.

|Grandeur|61 · 3313 et 125 µm|62 · 1080 et 145 µm|
|---|---:|---:|
|Impédances nominales suivant le plan supérieur|85,68 à 93,70 Ω|88,84 à 90,60 Ω|
|Gravure et permittivité variables|79,13 à 101,48 Ω|82,35 à 97,94 Ω|
|Écart géométrique maximal entre D+ et D−|4,825 mm|4,598 mm|
|Décalage temporel simulé maximal|20,35 ps|18,91 ps|
|Excursion maximale de mode commun|18,31 mV|16,93 mV|

Les [36 sections](modes.csv) croisent deux cartes, deux hypothèses de plan supérieur, trois largeurs de 90 à 110 µm à entraxe inchangé et trois facteurs de permittivité de 0,95 à 1,05. Le [banc LTspice](paire62.cir) fait varier orientation, capacité des traversées et temps de montée pour chaque section. Les [288 cas](transmission.csv) utilisent des lignes sans pertes. Les parties externes gardent 45 Ω et 6 ps/mm. La section uniforme interne est extrapolée aux coudes. Cette approximation ignore les changements de mode et la géométrie des perçages.

**Marge à confirmer.** À épaisseurs de résine fixées, les 18 sections de 62 restent entre 81 et 99 Ω dans le modèle. En appliquant aussi ±10 % aux isolants internes dans deux cas défavorables, le [calcul de sensibilité](hauteur.csv) donne 79,42 et 100,72 Ω au maillage de 1,5 µm. Cette variation est une hypothèse. La tolérance de la carte finie ne spécifie pas chaque isolant séparément. Demander à JLCPCB les épaisseurs pressées, plages de gravure, permittivités et compensation prévues. Exiger une vérification par coupon du jeu validé avant de figer ces dimensions.

## 2. Contrôler le routage et les transitions

Un premier déplacement intégral de D− a laissé seulement 95 µm au cuivre de U4. Le tracé final répartit le déplacement entre D+ et D−. [ERC](Marge-erc.rpt), [DRC et parité](Marge-drc.rpt) ne signalent plus de défaut. Les deux diodes restent en ligne. Les [35 750 échantillons](reference.csv) sur la bande centrale de 16 mm se projettent tous sur GND. Le [contrôle des couches supérieures](opposition.csv) confirme que la section réelle n’est pas uniforme. Hors de la bande, les dégagements de plan persistent.

Le [guide USB Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html#usb) demande des trajets de longueur égale et des vias de masse proches. Sur les cinq [transitions de signal](traversees.csv), seules deux disposent de deux voisins GND à moins de 1 mm, critère interne. Les [écarts de longueur](ecarts.csv) restent à réduire. Les chiffres de LTspice ne suffisent pas à approuver les transitions ou l’immunité IEC. Refaire les essais en maintenance, dans les deux orientations et à la charge éteinte. ES4 et IN8 restent ouverts.

## 3. Adapter le boîtier à la carte

La face F.Cu est prise comme appui à Y = 1,5 mm pour préserver le jeu thermique côté module. La carte et les [corps au dos](corps.csv) sont recalés pour 0,918, 1,0196 et 1,122 mm. Les extrêmes reprennent 1,02 mm ±10 %. Les modèles représentent des réserves nominales de composants. [Aucune intersection de facettes détectée](contacts.csv) sur les composants déplacés hors carte.

Le [balayage initial](insertion.csv) et le [balayage modifié](passage.csv) comptent chacun 972 combinaisons. Trois rectangles de surmoulage, quatre retraits et 27 positions sont testés pour chaque épaisseur. Le retrait est la distance supposée entre la bouche du connecteur et l’épaulement de la fiche en position engagée. Les écarts atteignent ±0,15 mm transversalement et ±0,2 mm suivant l’insertion. Le bouchon est retiré pour cet essai.

- Pour les retraits de 0,7 et 1 mm, 468 cas sur 486 sont libres dans la coque initiale. Les 18 interférences concernent la fiche de 14 × 7 mm à la cote haute du PCB. La fiche de 12,8 × 6,6 mm passe les 162 combinaisons correspondantes.
- Le dégagement prolonge localement la découpe jusqu’à Y = 7,94 mm, avec un rayon de 0,32 mm. Le centre de la réserve de bouchon passe à Y = 4,07 mm. Les 486 cas sont libres. La paroi locale passe de 1,2 à 1,06 mm. Le maillage reste fermé. Des collisions subsistent à 0,4 mm de retrait ou moins.
- Vérifier la fiche réellement achetée et la flexion sous traction. La rotation et la compression du joint ne sont pas simulées. Mesurer la tenue du bouchon et les entrées d’eau avant et après vibrations. Conserver la paroi initiale tant que la gamme de câbles le permet.

## Reproduction

Avec Python 3.12 ou ultérieur, NumPy et SciPy, exécuter python3 modes.py puis python3 hauteur.py. Lancer paire62.cir en batch dans LTspice. Exécuter bash verifier.sh sous KiCad 9 avec pcbnew, Shapely et Blender 5. Les deux boîtiers emploient la même carte et le même banc électrique.
