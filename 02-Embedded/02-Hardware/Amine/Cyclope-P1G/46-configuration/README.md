# 46 · Reconnaissance du câble USB-C et retour ESD

**Décision de revue** — [Poursuivre sur la carte Config](KiCad/Config/Principal.kicad_pro). Les deux liaisons manquantes de CC2 sont rétablies. Les 15 connexions encore ouvertes, dont GATE, interdisent la fabrication. L’insertion et la charge réelle dans les deux orientations restent à démontrer.

## Lire la carte

Le port se présente comme consommateur grâce à deux résistances indépendantes de 5,1 kΩ. J1.A5 rejoint R1 et D3. J1.B5 rejoint R2 et D4. Le câble connecte l’une des voies à la source. Il n’existe ici aucune mesure de la tension CC par l’ESP32. Le câblage passif seul ne permet donc pas de déduire le courant autorisé dans le logiciel. Garder la limitation basse jusqu’à autorisation.

- R2 a tourné de 180°. D4 a tourné de 180° et son centre s’est rapproché du connecteur de 0,70 mm. CC2 utilise 3,04 mm de cuivre au dos, sans changement de couche. Le via supplémentaire rejoint la masse dans la plage 2 de D4. PG_N, GATE, UART_RX et USB_DM ont été déviés localement. Les composants et leurs [références d’achat](ensemble.csv) restent inchangés.
- [ERC](Config-erc.rpt), [DRC et parité](Config-drc.rpt) sous KiCad 9.0.8 ne signalent aucune violation géométrique ou erreur de brochage. Le contrôle complémentaire suit chaque voie à travers R19 et R20. La [table 3-1 d’Espressif](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) confirme D− sur la plage 13, GPIO19, et D+ sur la plage 14, GPIO20. La première version du contrôle inversait les deux numéros. Le circuit était correctement connecté.
- Le [via D4.2](vias.csv) de 0,15 mm laisse 75 µm de cuivre nominal entre trou et bord de plage au point le plus proche. Faire valider remplissage, métallisation [POFV](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv) et assemblage. Les 286 vias et la géométrie des pastilles restent à qualifier en vibration.
- Le [montage Blender](Cyclope-Config.blend) montre le seul contact de faces prévu entre U4 et la réserve thermique. Les tolérances, la tenue du joint et le débattement de la fiche en traction restent à mesurer.

## Détection par la source

Le [banc CC](cc46.cir) confronte les niveaux aux figures 1-6 et 1-7 du [guide TI SDAA284](https://www.ti.com/lit/an/sdaa284/sdaa284.pdf). Modèle à rappel vers 4,75 ou 5,5 V, deux extrêmes de Rp et de Rd, deux orientations. La charge de 200 pF du câble est une hypothèse. La fuite de chaque diode est assimilée à 50 MΩ. Mesure à 119 µs. Les 5,5 V sont appliqués au modèle du rappel CC, sans alimentation du chargeur.

|Rp côté source|Fenêtre de détection retenue|Tensions sans défaut|Cas dans la fenêtre|
|---|---|---|---:|
|56 kΩ ±20 %|0,272 à 1,320 V|0,332 à 0,567 V|16/16|
|22 kΩ ±5 %|0,713 à 1,320 V|0,852 à 1,087 V|16/16|
|10 kΩ ±5 %|0,880 à 2,155 V|1,542 à 1,934 V|16/16|

Dans les [240 cas simulés](cc46.csv), la marge minimale sans défaut vaut 60 mV. Une résistance active ouverte supprime la détection dans 48/48 cas. Une fuite de 10 kΩ vers la masse la laisse possible dans 28/48 cas et un pont de 1 kΩ entre voies dans 24/48 cas. Une fuite de 10 kΩ vers la source place les 48 cas hors fenêtre. Un connecteur humide peut donc encore être reconnu. Maintenir les essais d’infiltration, y compris fiche vers le bas et câble inséré.

## Effet sur les données et la protection

|Orientation|Écart des trajets D+ et D− avant / après|Écart temporel maximal avant / après|
|---|---:|---:|
|A|4,10 / 5,81 mm|26,68 / 36,17 ps|
|B|9,43 / 9,84 mm|57,27 / 59,41 ps|

Les [chemins](chemins.csv) additionnent les axes de cuivre jusqu’aux résistances et au module, avec 1 mm par via traversé de face à face et 0,75 mm estimé de B.Cu à In2. Les [72 simulations](donnees46.csv) comparent les deux lots avec trois impédances individuelles, trois fronts et deux capacités de via. Le [modèle](donnees46.cir) réduit chaque voie à son trajet actif et à une terminaison de comparaison de 45 Ω. Il ignore les dérivations, le couplage réel et le câble. La dissymétrie s’aggrave. Revoir la paire après raccordement des autres signaux et vérifier les deux orientations à l’oscilloscope. Aucune conclusion de conformité USB à partir de ces écarts.

Les [96 essais ESD](esd46.csv) utilisent une rampe de courant stylisée de 1 ns et des hypothèses de 0,3 ou 0,7 nH/mm. À 30 A, passer de 0,3 à 3 nH de retour porte le rebond de masse estimé de 9 à 90 V. Le [modèle](esd46.cir) illustre la sensibilité à l’inductance. Les résistances dynamiques de 0,32 et 0,38 Ω du [TPD1E10B06](https://www.ti.com/lit/ds/symlink/tpd1e10b06.pdf) sont extraites entre 10 et 20 A. Leur prolongement à 30 A et le coude à 6 V ne prédisent pas la tension résiduelle réelle. Le lot 45 ayant CC2 ouverte, il ne sert pas de référence de protection sur cette voie.

**ES1 et IN8 restent ouverts.** Exécuter [VE1 et VE4](../02-esd/README.md) dans le cadre [IEC 61000-4-2:2025](https://webstore.iec.ch/en/publication/68954), surveiller les deux CC, USB5, VBUS et le verrou. Vérifier après stress la détection dans chaque sens, les courants de fuite, la charge et l’absence de réveil intempestif. Les simulations ne remplacent pas ces essais sur produit.

## Reproduire

Depuis ce dossier, utiliser KiCad 9, Python avec pcbnew et Shapely, puis Blender. La reconstruction utilise le lot 45 et [les nouvelles coordonnées](liaisons.txt). Les contrôles suivants lisent la carte archivée.

```bash
d=$(mktemp -d)
bash verifier.sh "$d"
python3 controle.py
python3 mesurer.py
python3 chemins.py
python3 enveloppes.py
blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py
```

Lancer les trois fichiers .cir dans LTspice en mode batch et exécuter python3 essais.py. Si la géométrie évolue, reporter les longueurs de chemins.csv dans les bancs avant de recalculer.
