# H24 · Détection matérielle de la chute de PG

**Décision.** Écarter le condensateur seul. Garder le BSS806N comme témoin de laboratoire. L’impulsion transmise à STOP_N dépend du délai depuis la libération de PG et de la pente de SYS. Le circuit peut manquer un défaut précoce ou dépasser les limites absolues. Aucune variante autorisée pour le routage.

[Mesures LTspice](bilan.txt) · [Schéma du témoin](suivi/Verrou.pdf) · [AMDEC](AMDEC.csv) · [Verrou H23](../23-kill/README.md)

## 1. Fonction visée

Pendant les 495 à 605 ms où U84 ignore KILL, retirer l’autorisation de marche au moyen de U81. Celui-ci réinitialise ARM et MEM quand STOP_N est bas. Après cette fenêtre, conserver la voie PG vers KILL. Le test H24 isole le transfert électrique de PG à STOP_N. La réponse de U81 et les changements d’état de U82, U83 et U84 ne sont pas rebouclés. Aucun succès de ce banc ne prouve à lui seul un arrêt complet.

Le [MAX811T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) demande une impulsion basse de 10 µs, avec MR à 0,25 SYS au plus pour les conditions spécifiées. [MR](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) et [KILL](https://www.ti.com/lit/ds/symlink/tps3424.pdf) ont une limite absolue haute de SYS + 0,3 V. Un dépassement calculé impose une revue même si la logique ne change pas d’état. Les clamps réels et leur courant ne sont pas modélisés.

## 2. Essais de principe

* [Condensateur seul](front.csv), 252 cas. C241 de PG à STOP_N. Avec 100 kΩ et 4,7 nF, la montée de PG pousse MR jusqu’à 1,02 V au-dessus de SYS. La durée basse minimale après stabilisation est de 4,58 µs. Avec 510 kΩ et 4,7 nF, la libération de PG est plus lente et la chute après 1 ms n’obtient aucun niveau bas. L’excursion rapide de SYS reste problématique. Les valeurs 510 kΩ et 22 nF servent à la sensibilité.
* [Grille retardée](mos.csv), 252 cas. Q241 a sa source sur PG et son drain sur STOP_N. R241 relie PG à sa grille et C241 relie sa grille à GND. Sur front descendant, la charge de grille entretient la conduction. Sur ordre volontaire, la diode interne peut conduire de PG vers STOP_N. Son courant réel est à caractériser. Avec R11 de 100 kΩ, R241 de 39 kΩ et 4,7 nF, le critère renforcé ci-dessous ne tient que 3,67 µs au pire après 1 ms.
* [Comparaison de la référence de C241](suivi.csv), 336 cas. Les variantes 0 à 3 utilisent GND, les suivantes SYS. R11 vaut 39 kΩ pour les indices pairs, 100 kΩ pour les impairs. C241 vaut 4,7 nF pour 0, 1, 4 et 5, sinon 3,3 nF. R241 vaut 39 kΩ. La variante 7 réduit l’excès sur KILL de 327 à 10 mV face à la variante 3 lors de l’excursion de 1 ms. Le couplage depuis SYS doit aussi être vérifié à froid.
* [Sensibilité temporelle](vitesse.csv), 120 cas. Variante 7. Le temps balayé désigne soit le retard du défaut après la libération de PG, soit la durée de chaque rampe de SYS. Ces deux expériences sont distinctes.

## 3. Ce que montrent les résultats de la variante 7

Le critère renforcé cumule le temps où MR est bas et VGS dépasse 1,8 V, point de caractérisation du transistor. Le cumul peut surestimer une impulsion continue. Le seuil de 1,8 V n’est pas le seuil de début de conduction. Les minima sont pris sur les six profils.

|Défaut ou perturbation|Résultat|
|---|---|
|PG bas 2 ms après stabilisation|32,08 µs au minimum au critère renforcé|
|PG bas 15 µs après stabilisation|13,60 µs au minimum au même critère|
|PG bas 2 µs|Impulsion manquée dans au moins un profil|
|Défaut entre 1 et 200 µs après libération|Au moins un profil sans passage bas pour chaque retard testé|
|Retards de 400, 800 et 1 000 µs|Critère renforcé pendant respectivement 0, 2,93 et 13,55 µs au pire|
|Rampes de SYS de 25 µs|Excès de 428 mV sur MR et 343 mV sur KILL|
|Rampes de SYS de 50 µs|Excès de 222 et 212 mV. Aucune garantie entre les points testés|
|Rampes de SYS de 1 µs|Excès de 1,224 et 0,718 V. Variante rejetée en l’absence de borne sur la pente réelle|

Les perturbations reproduisent un changement de SYS vers 4,8 V puis un retour à sa valeur initiale. Elles ne reproduisent pas directement le branchement USB, le comportement du PMIC, ni les appels de courant réels. Le banc commence avec SYS déjà établi. Un défaut non signalé par le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) reste invisible. Prévoir une surveillance indépendante de V33 et vérifier son impact sur RESETB, PWDN et MCLK.

## 4. Composants et hypothèses

[Infineon BSS806N](https://www.infineon.com/assets/row/public/documents/non-assigned/49/infineon-bss806n-datasheet-en.pdf), [copie vérifiée](https://datasheet.lcsc.com/datasheet/pdf/1a27cffd4817463ede8cc13ebba8fd05.pdf), page 1, SOT-23, 1 grille, 2 source, 3 drain. [C151480](https://jlcpcb.com/partdetail/C151480), 4 018 pièces relevées, 0,0759 à 0,1835 USD. Limite VGS ±8 V. La classe HBM 0 impose des précautions de manipulation et ne qualifie pas l’immunité IEC du produit. Le [PMZB290UNE](https://assets.nexperia.com/documents/data-sheet/PMZB290UNE.pdf) C222570 est plus petit, avec 9 694 unités relevées. Son boîtier SOT883B reste à qualifier et sa fuite grille spécifiée à 8 V atteint 2 µA contre 100 nA. Aucun achat.

Modèle MOS de niveau 1 construit pour la sensibilité, avec Vto de 0,30 ou 0,75 V, Kp supposé de 12 A/V², capacités fixes issues des valeurs typiques et maximales, résistance de fuite de 80 MΩ. Aucun modèle fabricant utilisé pour ces quatre bancs. La diode, le seuil à faible courant, les capacités et la température ne sont pas qualifiés. VDS minimal simulé de −0,611 V lors des essais de la variante 7. Contrôler le courant de diode sur banc avant toute réutilisation.

SYS de 3,16, 3,7 ou 4,8 V avec deux combinaisons de rappel MR, capacités parasites, fuite et commande. PG est limité à 1 mA avec deux caractéristiques hypothétiques respectant 0,4 V à 1 mA. Les profils sont corrélés. Les tests 0 à 6 couvrent défaut établi, défaut précoce, impulsion de 15 µs, excursion lente, excursion rapide, impulsion de 2 µs et arrêt volontaire. Les 960 simulations incluent les répétitions entre bancs.

## 5. KiCad et nomenclature

|Projection|Codes / poses du verrou|Rectangle mm²|Coût indicatif USD|Non routées|
|---|---|---|---|---|
|[H23](../23-kill/pilote100/Verrou.pdf)|14 / 18|141,03|2,0121 à 3,0336|44|
|[Passif](passif/Verrou.pdf)|14 / 19|141,03|2,0195 à 3,0493|46|
|[Actif, grille vers GND](actif/Verrou.pdf)|15 / 21|186,00|2,0960 à 3,2340|50|
|[Suivi, grille vers SYS](suivi/Verrou.pdf)|16 / 21|186,00|2,1052 à 3,2478|50|

C1518207 existe déjà sur C37 de H19. Le témoin suivi ajouterait donc une référence et trois poses au produit Ac ou B à périmètre inchangé, soit 119 poses avant les autres corrections. Le coût concerne les pièces seules. Les rectangles ne tiennent pas compte des pistes.

KiCad 9.0.8, projections temporaires sur 42 × 19 mm, quatre couches, passifs 0402 et 0603. Les trois essais donnent zéro erreur ERC, zéro écart de parité et zéro violation géométrique à 0,15 mm. Six écarts à 0,20 mm sur U83 restent ouverts. Le code DRC 5 signale les connexions manquantes. [ERC](suivi/erc.rpt), [DRC et parité](suivi/drc.rpt), [DRC à 0,20 mm](suivi/drc-020.rpt). Aucun contrôle produit complet 3D, routage ou PCBA.

## 6. Reproduction

Lancer python3 mos.py depuis H24, exécuter les quatre .cir avec LTspice 26.2.1 -b et normaliser les chemins et fins de ligne des journaux. Les reprises par Gmin figurent dans les journaux. Lancer python3 controle.py > bilan.txt puis python3 kicad.py. Conserver catalogue.csv pour retrouver les prix de cette révision. Les CSV électriques utilisent les unités SI.
