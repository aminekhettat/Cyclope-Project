# F5, F6 et F7 · Détecter un pont entre sondes

**Retenir pour le prochain banc le verrou 67 avec deux sondes 67 de 10 kΩ. Ne jamais le raccorder aux sondes de 100 kΩ du lot 66.** Les trois cartes ont les mêmes dimensions et les mêmes plages de soudure que précédemment. Les seuils ont changé. Un mélange de versions peut autoriser la marche à chaud.

[Verrou KiCad](KiCad/Protege.kicad_pro) · [Schéma](Verrou.pdf) · [Sonde KiCad](Sonde/KiCad/Sonde.kicad_pro) · [Schéma de sonde](Sonde/Sonde.pdf) · [Nomenclature groupée](ensemble.csv) · [Encombrements et faisceau conservés](../66-fils/Cyclope-Fils.blend)

## Pourquoi séparer les tensions ?

Au lot 66, un pont électrique mélangeait deux signaux dont les tensions normales étaient identiques. La valeur obtenue pouvait sembler plausible aux deux comparateurs. Avec cette révision, le signal A doit rester dans une plage basse et le signal B dans une plage haute. Un court-circuit franc impose pratiquement la même tension aux deux entrées. Au moins un comparateur doit alors demander l’arrêt.

|Paramètre à 2,8 V|A, côté couvercle|B, côté corps|
|---|---:|---:|
|Rappel vers AON|R15 de 100 kΩ|R20 de 10 kΩ|
|Résistances de référence du haut vers la masse en kΩ|R16 à R19 de 10, 100, 47, 10|R21 à R24 de 10, 47, 100, 100|
|Tension de la CTN à 25 °C|0,255 V|1,400 V|
|Plage autorisée nominale|0,168 à 0,956 V|1,089 à 2,179 V|
|Coupure chaude nominale|37,35 °C|37,35 °C|

La tension mesurée vaut AON × Rctn / (Rappel + Rctn). Pour les deux voies, la résistance au déclenchement chaud vaut environ 6,37 kΩ. La conversion en température utilise le modèle B de la [Murata NCP18XH103F03RB](https://www.lcsc.com/product-detail/C13564.html) de 10 kΩ à 25 °C et 3 380 K entre 25 et 50 °C. Les calculs hors de cet intervalle sont des extrapolations.

Les [2 048 calculs indépendants](coins.csv) croisent deux valeurs d’alimentation, les tolérances de ±1 % des composants et les décalages de ±3 mV des deux comparateurs. La séparation minimale à alimentation commune atteint 98 mV à 2,7 V et 106 mV à 2,9 V. Cette marge concerne les seuils statiques. Le [LM393LV](https://www.ti.com/lit/ds/symlink/lm393lv.pdf) ne comporte pas d’hystérésis interne. Le comportement avec bruit et décalage de masse reste à mesurer.

## Ce qui échoue encore

![Simulation des ponts résistifs entre les deux sondes](pont.svg)

Le [banc de pont](pont67.cir) et une résolution indépendante des équations des deux nœuds concordent sur les [120 points](pont.csv). Avec 5 kΩ pour simuler la face A chaude et 10 kΩ pour B, les ponts de 22, 47 et 100 kΩ empêchent l’alarme. Ces trois échantillons ne délimitent pas exactement la zone dangereuse. Une fuite de AON vers la sonde peut aussi masquer le défaut. Conserver IN26 et IN27 ouverts.

|Banc LTspice|Résultats et limites|
|---|---|
|[396 séquences du verrou](fils.csv)|72 ouvertures simples et 18 courts-circuits de 1 Ω entre signaux suivis d’une inhibition ou d’un arrêt. Après suppression de ces défauts EN reste sous 0,1 V jusqu’à la fin des fenêtres. Les 18 témoins s’allument volontairement. Les scénarios 10, 11, 12 et 15 conservent une marche indésirable ou un niveau non garanti.|
|[288 ouvertures](delai.csv)|Toutes sont détectées avec 30 pF à 1 nF et des fuites vers la masse de 470 kΩ à 1 GΩ. Temps cumulé au-dessus du seuil bas après ouverture inférieur à 36 µs sur A et 9 µs sur B. Les 48 cas à 470 kΩ du lot 66 échouaient. Comparateurs idéalisés, hors délai du superviseur.|
|[192 balayages thermiques](seuil.csv)|À sec, 35,56 à 39,23 °C sur A et 35,97 à 38,78 °C sur B. Avec 1 MΩ vers AON, le seuil peut atteindre 42,01 °C sur A. À 100 kΩ, il peut dépasser 60 °C. Ces tensions ne mesurent pas la température de la peau.|
|[36 essais de substitution](erreur.csv)|Une ancienne sonde de 100 kΩ donne une alarme à 25 °C mais peut laisser passer 40 °C sur A et 50 °C sur B. Avec la bonne sonde, les deux voies autorisent 25 °C et interdisent 40 °C aux valeurs nominales.|

Les cinq bancs comptent 1 032 exécutions. Les défauts simulés restent dans les journaux. Le test du verrou s’appuie sur le [modèle de la révision 66](../66-fils/README.md), avec un chronogramme USB imposé et des bascules comportementales. Une marche après la fin des fenêtres ou sous un autre profil de tension reste à vérifier.

## Coût énergétique et composants

Les deux ponts de référence et les deux sondes consomment ensemble 193,12 µA à 25 °C et 2,8 V contre 57,79 µA au lot 66. Le supplément permanent vaut 3,25 mAh par jour sur AON. Les comparateurs et le régulateur ne sont pas inclus. À 25 °C la CTN B dissipe environ 0,196 mW contre 0,0065 mW pour A. Caractériser cet autoéchauffement après collage. Les contraintes de [dissipation et d’autonomie](../65-tempe/README.md) restent ouvertes.

La [CTN C13564](https://jlcpcb.com/partdetail/C13564) remplace C71280 sur les deux cartes. La résistance [C25792](https://jlcpcb.com/partdetail/C25792) de 47 kΩ est déjà présente sur la carte principale. Les deux références étaient signalées en stock au [relevé JLCPCB](catalogue.csv). Le groupe de cartes reste à 60 références et 194 positions codées. Les [contrôles](controle.txt) comparent les pistes, vias et pastilles des deux cartes au lot 66. ERC, DRC, parité et liaisons ouvertes sont à zéro pour les deux projets. La CAO du lot 66 conserve les mêmes volumes de réservation. Les fils et les colles restent hors nomenclature électronique.

## Réception sur mannequin

1. Vérifier le marquage 67 sur le verrou et 10k sur chaque sonde. Avant raccordement, stabiliser les sondes à 25 °C, relever leur température et mesurer séparément leurs résistances avec un courant de mesure faible. À exactement 25 °C, la plage nominale est de 9,90 à 10,10 kΩ. Inclure les incertitudes du thermomètre et de l’ohmmètre. Isoler toute pièce douteuse.
2. Sur émulateur, vérifier les tensions A et B et interrompre chaque conducteur. Rebrancher, commuter l’USB et confirmer que la marche exige un nouvel appui.
3. Injecter des ponts progressifs entre les signaux et vers les alimentations. Refaire après humidité et vibration. Contrôler aussi les températures de coque lors du décollement d’une sonde et en présence de bruit près des seuils. Aucune validation de port humain n’est acquise.

Relancer les fichiers .cir dans LTspice puis bash verifier.sh avec KiCad 9, pcbnew et NumPy. Le [calcul de dimensionnement](dimension.py) et le [contrôle de résultats](bilan.py) produisent les tableaux, le [bilan numérique](bilan.txt) et la carte des défauts.
