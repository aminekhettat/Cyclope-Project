# 87 · Anticiper le blocage pendant la montée de SYS

**Variante écartée pour intégration.** La commande volontaire gagne de la marge. Un court-circuit de C42 impose cependant 265 mW à R27 dans le modèle. De plus, avec une fuite USB de 1 kΩ et une montée de SYS en 5 µs, EN peut atteindre 1,29 V après franchissement du seuil de surveillance de 1,60 V.

[Schéma principal](Principal.pdf) · [Verrou](Protege.pdf) · [KiCad principale](KiCad/Marge/Principal.kicad_pro) · [KiCad verrou](KiCad/Protege.kicad_pro) · [Montage](Cyclope-Front.blend)

## Hypothèse de conception

Sur la [paire 86](../86-isolement/README.md), D5 coupe le retour vers RUN. Les deux rappels de EN chargent la sortie. Les porter de 5,1 à 10 kΩ réduit le courant et augmente la tension disponible. La paire 87 conserve D5. C41 passe à 3,3 nF C0G. R42 passe à 4,7 kΩ, ce qui ramène le courant de maintien à environ 0,92 mA sous 4,4 V. C42 de 10 nF en parallèle sur R42 transmet le front de SYS à la grille de Q2. L’effet est temporaire. Si R42 est ouverte, la protection finit par disparaître.

## Vérification par sept bancs LTspice

Les seuils restent ceux du [lot 86](../86-isolement/README.md). Lorsque SYS franchit 1,60 V à la montée, viser EN au plus à 0,40 V sans appui et au moins à 1,20 V après commande. Les durées de montée s’entendent de 0 à 4,4 V. Les modèles de transistors sont exploratoires.

|Essai|Résultat et portée|
|---|---|
|[Seuil](seuil.csv), 32 cas|Sur la base 86 avec une chute imposée de 1 V et une source de 2,4 V, le minimum à sec passe de 1,183 V à 1,279 V avec les deux rappels de 10 kΩ au coin −1 %. Marge de 79 mV avant autres dispersions.|
|[Pont capacitif](pont.csv), 192 cas|À 4,7 kΩ et 3,3 nF, le maximum passe de 4,385 V avec un couplage de 1 pF à 0,229 V avec 10 nF. Ce balayage initial lie C41 au coefficient des condensateurs de découplage. Cette hypothèse favorable à faible capacité est corrigée dans le banc suivant.|
|[Reprise](reprise.csv), 192 cas|C41 et C4 fixés à 3,465 nF, C42 entre 2,5 et 13,8 nF. Sous 1 kΩ, maxima de 1,290 V en 5 µs, 0,324 V en 10 µs et 0,124 V en 20 µs. Même avec 10 nF sur C42, le front le plus rapide laisse 0,5934 V, état indéterminé.|
|[Marche et arrêt](compact.csv), 200 cas|Sans défaut, 2,070 V au moins à sec en marche. Moins de 0,116 V à l’arrêt sous 1 kΩ, jusqu’à 0,962 V sous 100 Ω.|
|[Câble](coupure.csv), 64 cas|Sous 1 kΩ, ouvrir uniquement EN en marche laisse jusqu’à 4,778 V. Après ordre d’arrêt, moins de 0,116 V sur la fenêtre finale.|
|[Prise USB](prise.csv), 144 cas|Sous 1 kΩ, EN atteint au plus 0,157 V au repos et reste au-dessus de 1,308 V en marche. Excursion de INH jusqu’à −0,86 V en marche. Contrôler le rebond de masse et le courant transitoire au banc.|
|[Pannes](panne.csv), 32 cas|0 sain, 1 C42 ouverte, 2 en court-circuit, 3 R42 ouverte. En cas 2, environ 265 mW sur R27 entre 8 et 12 ms. En cas 3, jusqu’à 4,383 V sur EN après arrêt sous fuite. Une fenêtre de simulation ne fixe pas une température finale.|

## Contrôles de fabrication et essais restants

Les [deux cartes](controle.txt) passent ERC et DRC avec parité. Les pistes et vias précédents sont conservés. Deux pistes de 0,10 mm ajoutent 8,343 mm sans via supplémentaire. La [distance calculée](proximite.csv) entre INH et l’ancrage oblong S1 du connecteur USB atteint seulement 0,103 mm. Le calcul tient compte des extrémités arrondies. Rechercher une autre sortie ou un autre emplacement avant fabrication. Blender ne relève pas d’intersection sur le volume nominal de C42. Contrôler le logement et l’accès à la soudure après intégration du connecteur.

Les [quatre codes concernés](catalogue.csv) étaient disponibles lors de la lecture JLCPCB. La [nomenclature](ensemble.csv) compte 208 positions d’achat et 63 codes. Rejouer les sept .cir puis `bash verifier.sh` avec les outils du lot 86. Consulter le [bilan numérique](bilan.txt). Le script variante.py reconstruit les deux projets depuis le lot 86.

Avant tout essai porté, limiter le courant sur émulateur, vérifier les deux commandes aux extrêmes de température et caractériser C42 sous polarisation. Sur charge fictive, mesurer SYS, INH, EN et V33 lors des reprises partielles et des coupures. Qualifier la dissipation en défaut et l’immunité [ESD](../02-esd/README.md) après correction. IN41 à IN43 restent ouverts.
