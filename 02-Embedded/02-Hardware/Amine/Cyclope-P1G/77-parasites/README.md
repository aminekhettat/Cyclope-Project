# F3, F4 et F7 · Éviter les faux signaux de vie sur un fil coupé

**Proposition de banc à tester comme un ensemble.** Sur la [principale 77](KiCad/Marge/Principal.kicad_pro), monter R404 à 330 Ω. Relier TP46 à J13 des [touches 77](KiCad/Touches.kicad_pro), qui reçoivent C3 de 3,3 nF en parallèle sur R11 de 2,2 kΩ. TP21 reste réservé à la mesure. L’ESP32-S3 et la LED sont conservés.

[Schéma principal](Principal.pdf) · [Schéma des touches](Touches.pdf) · [Assemblage](Cyclope-Filtre.blend) · [202 positions, 62 références](ensemble.csv) · [Résultats chiffrés](bilan.txt)

## Décision de conception

Un fil coupé n’isole pas complètement deux conducteurs voisins. Quand une tension varie, leur capacité mutuelle transfère de la charge. Exemple sur le [banc de coupure](ouvert77.cir) avec une ligne à 3,6 V, un couplage de 60 pF, une entrée de 30 pF et une fuite de 100 MΩ. Le diviseur capacitif donne environ 3,6 × 60 / (60 + 30) = 2,4 V lors du front. LTspice indique 2,370 V. Avec C3 à sa tolérance basse, le pic tombe à 0,067 V. Ces valeurs sont des tensions de broche simulées. La reconnaissance d’un front dépend aussi de sa durée.

C3 augmente le courant appelé au front. Comparaison exploratoire sur 72 cas par branche, alimentation de 3 à 3,6 V, masse décalée de ±200 mV ou nulle et inductance du fil de 40 à 180 nH.

|Hypothèse simulée|Maximum dans la sortie modélisée de 25 Ω|Marge minimale au-dessus du seuil haut|
|---|---:|---:|
|[68 Ω au départ, C3 nominal](charge.csv)|42,9 mA|562 mV|
|[68 Ω au départ et 333,3 Ω en réception](serie.csv)|42,1 mA|225 mV|
|[330 Ω au départ et C3 en réception](source.csv)|28,8 mA|287 mV|

La troisième configuration réutilise le [330 Ω du verrou](https://jlcpcb.com/partdetail/C25104) et le [condensateur C0G de C37](https://jlcpcb.com/partdetail/C1518207). Les deux figuraient en stock au [relevé](catalogue.csv). Le courant mesuré dans le modèle inclut les 12 pF de carte avant R404. Les bancs exploratoires diffèrent par les fronts, durées et capacités. La comparaison sert au choix initial. Seule la troisième configuration est intégrée, avec des fronts de 2 ns et les tolérances ±1 % et ±5 % de R404 et C3. Les 72 plateaux sont corrects. Le minimum est −0,172 V. Vérifier la vitesse réelle des fronts, la tenue du GPIO et la marge aux seuils sur table. La constante de temps (355 Ω en parallèle avec 2,2 kΩ) × 3,3 nF vaut environ 1 µs. Conserver les impulsions de 1 ms du lot 74.

## AMDEC IN30 maintenue ouverte

Sur le [banc de défaut prolongé](pont77.cir), une ligne voisine commute pendant 120 µs. Le calcul couvre un GPIO figé bas, figé haut ou déconnecté et une différence de potentiel imposée à la ligne perturbatrice. Les limites proviennent des pages 11 à 13 du [STWD100](https://www.st.com/resource/en/datasheet/stwd100.pdf). Un signal est compté comme traversant les deux seuils lorsque ses plateaux sont ≤ 0,3 VCC et ≥ 0,7 VCC.

|Pont résistif|État attendu perdu ou incertain|Deux seuils traversés|Limites absolues franchies|
|---|---:|---:|---:|
|10 kΩ, 47 kΩ et 100 MΩ|0/36|0/36|0/36|
|1 kΩ|8/12|3/12|0/12|
|100 Ω|12/12|12/12|2/12|
|1 Ω|12/12|12/12|12/12|

[72 résultats](pont.csv). Les diodes internes ne sont pas modélisées. Un pont conducteur durable peut entretenir de fausses impulsions. Écarter WDI des lignes actives, prévoir un retour de masse adjacent, isoler les soudures et assurer la reprise de traction. Vérifier d’abord les défauts dangereux avec une charge factice. Sur le prototype, relever WDI, WDO, MR_N et V33 pendant le gel logiciel et l’ouverture du fil. Vérifier ensuite la tenue après vibrations, humidité et essais IEC séparés. Aucune conclusion de conformité ESD ou d’étanchéité.

## Vérification des deux cartes

Les rapports [ERC principal](Marge-erc.rpt), [DRC principal](Marge-drc.rpt), [ERC touches](erc.rpt) et [DRC touches](drc.rpt) ne signalent aucune violation. Les contrôles retrouvent les 16 signaux caméra et les 53 éléments de piste et vias vus côté boutons. Blender vérifie les volumes déplacés par rapport au lot 76. C3 et R11 laissent 1,8 mm sur le faux pack, les circuits U1 et U2 conservent 1,05 mm avant flexion ou dilatation.

Rejouer les sept fichiers .cir avec LTspice 26 puis lancer bash verifier.sh sous KiCad 9 avec pcbnew et Blender 5. Les paires coupure et charge, perte et serie, ouvert et source correspondent aux trois lignes du premier tableau. Le septième banc est pont. Les scripts principale.py et integrer.py reconstruisent séparément les projets et écrasent les copies de travail.
