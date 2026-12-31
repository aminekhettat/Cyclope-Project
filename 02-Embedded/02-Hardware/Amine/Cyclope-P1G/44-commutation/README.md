# 44 · Touche 3 et contrôle du convertisseur

[Ouvrir la carte](KiCad/Retour/Principal.kicad_pro) · [Voir le montage](Cyclope-Retour.blend) · [Lire les 96 essais](retour44.csv)

**Deux liaisons rétablies, 23 encore ouvertes.** Ne pas commander cette carte. [ERC](Retour-erc.rpt), [DRC et parité](Retour-drc.rpt) ne signalent aucune autre violation. La [nomenclature](ensemble.csv) reste identique au lot 43.

## Lire le routage

- BTN3 relie la broche 5 de J5 à R22, TP9 et la plage 38 du module ESP32-S3. La masse de J5.6 rejoint directement les plans par un via, ce qui libère le passage sous la plage. La longueur totale de cuivre BTN3 passe de 9,729 à 13,309 mm.
- TP42 se trouve maintenant en face arrière à X 109,10 et Y 80,90 mm dans KiCad, directement sur DCDC_PG. La longueur reste de 7,673 mm. Les essais à (109,00 / 81,00) et (109,50 / 80,85) mm empiétaient sur le bord ou les zones d’occupation. Contrôler l’accès de la pointe avant fermeture, en particulier près de J1.
- Sur [274 vias](vias.csv), 57 ont leur centre sur une plage. Le nouveau perçage de 0,15 mm laisse 0,285 mm entre son bord et celui de J5.6. Faire valider remplissage et métallisation [POFV chez JLCPCB](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv), puis vérifier la tenue du ruban sous vibrations. IN8 reste ouvert.
- Les [enveloppes Blender](corps.csv) reproduisent le contact U4 avec la réserve thermique du lot 42. Aucune autre intersection de faces relevée. Le modèle simplifié ne valide ni le joint, ni la pression du tampon, ni les dégagements de l’outil de test.

## Interpréter le banc LTspice

Le [circuit](retour44.cir) fait varier alimentation, tolérance des rappels, capacité du câble, fuite et impédance de sonde. Les capacités du cuivre et de la sonde sont des hypothèses. Le modèle force la commutation de PG. Il ne simule pas la régulation interne.

|Fonction|Critère|Résultat et décision|
|---|---|---|
|BTN3|[Seuils ESP32-S3](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) de 25 et 75 % de VDD|48/48 conformes à sec ou avec 100 kΩ vers la masse. 0/48 à 10 kΩ ou 1 kΩ. Conserver IN3 ouvert.|
|Rebond|Chercher si un relâchement parasite de 6 µs est visible|Dans les 48 cas conformes, il franchit le seuil haut. Exiger une stabilité temporelle et un relâchement avant la commande suivante. Tester sur les touches réelles.|
|TP42|Critère de lecture proposé de 25 et 75 % de V33|64/64 conformes avec 1 ou 10 MΩ. 0/32 avec 100 kΩ, car la sonde forme un diviseur avec R11. Employer une sonde ×10 de 10 MΩ et vérifier sa capacité.|

La sortie PG du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) est à drain ouvert, spécifiée pour absorber jusqu’à 1 mA. Le courant simulé dans R11 reste inférieur à 37 µA. TP42 est un point de mesure distinct de PG_N du chargeur. Aucune commande de sécurité ne doit dépendre d’une mesure manuelle.

## Reproduire

Depuis ce dossier, avec un répertoire temporaire vide, Python avec pcbnew, NumPy et Shapely, KiCad 9 et g++ disponibles, lancer les commandes suivantes.

```bash
d=$(mktemp -d)
bash ../41-arret/compiler.sh "$d"
bash route.sh "$d" 'BTN3 GATE'
python3 controle.py
python3 mesurer.py
python3 enveloppes.py
blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py
```

Le routage expérimental reste dans le répertoire temporaire. Comparer son drc.rpt et ses routes au [tracé retenu](Retour.txt). Les contrôles Python suivants portent sur la carte archivée. Exécuter retour44.cir en mode batch dans LTspice puis python3 essais.py. Ne fermer les risques qu’après essais physiques sur les deux orientations du produit.
