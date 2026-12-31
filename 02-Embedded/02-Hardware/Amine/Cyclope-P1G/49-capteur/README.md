# 49 · Mise en veille et réinitialisation de la caméra

[Projet KiCad](KiCad/Pilotage/Principal.kicad_pro) · [Affectations](interfaces.csv) · [Nomenclature](ensemble.csv) · [Volume Blender](Cyclope-Pilotage.blend) · [Résultats](bilan.txt)

**Décision pour le prototype** — Permuter deux voies de U302 et passer R305 et R306 à 2,2 kΩ. La liaison de chaque sortie à J2 et à son rappel est réalisée. Les deux entrées côté ESP32 restent à raccorder. Fabrication et mise sous tension suspendues.

## 1. Suivre le signal du processeur au capteur

|Commande|GPIO conservé|Entrée → sortie RJW|Destination|État demandé lorsque OE_N est haut|
|---|---|---|---|---|
|PWDN|13|7 → 15|J2.8|haut par R305 vers VIO|
|RESET|12|8 → 14|J2.6|bas par R306 vers GND|

Le [SN74AXC8T245 de TI](https://www.ti.com/lit/ds/symlink/sn74axc8t245.pdf), tableaux 4-1 et 7-1, regroupe les bits 5 à 8 sous DIR2. DIR2 à V33 permet d’intervertir les voies 6 et 7 aux deux extrémités sans toucher au logiciel. Avec OE_N haut, ce sont les rappels qui établissent les niveaux. Confirmer polarité, résistances internes, brochage de nappe et chronologie sur la référence exacte du module avant branchement.

[Contrôle KiCad](Pilotage-drc.rpt) et [ERC](Pilotage-erc.rpt) sans violation géométrique, écart de parité ou erreur électrique. Six connexions manquent sur BAT, INT_N, PWDN, RESET_ESP et SIO_D (deux). La [variante initiale](Initial-drc.rpt) à 10 kΩ présente les mêmes six ouvertures. Le script contrôle les seize affectations par netlist et distingue les conducteurs interrompus.

CRST totalise 6,18 mm sans via, CPWDN 12,94 mm avec trois vias, dérivations comprises. La branche de rappel contourne le bus CSCL. Sur les 294 vias, 70 sont en plage selon le modèle géométrique. POFV et empilage restent à confirmer chez JLCPCB. Le déplacement du via de R312 augmente sa marge trou-bord de 55 à 95 µm. Minimum global estimé 75 µm. Blender retrouve [le contact prévu de U4 avec la réserve thermique](contacts.csv). Les volumes simplifiés ne démontrent ni étanchéité ni pression de contact.

## 2. Dimensionner les rappels

Dans [repos49](repos49.cir) puis [fort49](fort49.cir), le pilote de 42 Ω impose les états opposés au repos et se déconnecte à 1 µs. On échantillonne les deux tensions 1 et 8 µs après. La marge en volts est le minimum de PWDN − 0,7 VIO et 0,3 VIO − RESET. Ces seuils sont des hypothèses de travail. Une marge négative déclenche une investigation.

|Fuite résistive adverse sur chaque ligne|Échecs à 1 µs puis 8 µs sur 32, 10 kΩ|Échecs avec 2,2 kΩ|Marge minimale à 1 µs avec 2,2 kΩ|
|---|---|---|---|
|1 GΩ|0 puis 0|0 puis 0|489 mV|
|100 kΩ|6 puis 0|0 puis 0|452 mV|
|22 kΩ|32 puis 32|0 puis 0|332 mV|
|10 kΩ|32 puis 32|0 puis 0|176 mV|

Balayage de ±1 %, 10 ou 60 pF plus cuivre et vias, fuite supplémentaire de 0 ou 10 µA, rappel interne de 288 kΩ typique selon TI §7.3.4 ou 144 kΩ en sensibilité. VIO vaut 1,8 V sur carte. Le cas exploratoire 2,8 V ne doit pas être appliqué au module. La fuite est une injection de défaut hypothétique. Les essais ne prédisent aucune probabilité de condensation.

En première approche, deux rappels contrariés absorbent 2 × 1,8 / 2200 ≈ 1,64 mA. [LTspice](fort49.csv) donne au maximum 1,634 mA sur la source à 1,8 V pendant la commande, soit 2,94 mW contre environ 0,65 mW idéaux avec 10 kΩ. À intégrer au budget en usage continu. R305 et R306 passent de C25744 à C25879 déjà employé sur R109. Le total des trois cartes reste de 174 pièces codées pour 58 références. Recontrôler le stock avant commande.

## 3. Contrôler les effets collatéraux

- [320 simulations de lignes](synchro49.csv) avec les hypothèses du lot 48. Les chemins 0 et 2 comparent HREF actuel et antérieur, 1 représente VSYNC, 3 XCLK et 4 PCLK. À 1,8 V, 14 cas sur 96 pour les chemins 0, 1 et 4 passent sous −0,5 V. La reprise de CHS ne résout pas IN7. Mesurer les fronts sur nappe avec le pilote réel.
- [72 simulations USB](usb49.csv) après déplacement de R19. Le plus grand décalage modélisé des deux orientations passe de 58,88 à 58,28 ps. Modèle sans couplage ni connecteur réel. Vérifier impédances et immunité ESD séparément.
- [128 simulations auxiliaires](auxiliaires49.csv) après déplacement des vias. Le calcul enveloppe utilise le réseau le plus long de chaque paire. À 100 pF, temps de montée maximal de 423 ns côté caméra et 216 ns côté batterie. Chute AVDD estimée à 7,19 mV sous 56 mA. Refaire avec nappe et régulateur mesurés.

**IN14 reste ouvert.** Sur carte complète et hors port, mesurer VIO, OE_N, PWDN et RESET à J2 au démarrage, à l’arrêt et en perte du contrôleur. Vérifier les délais et seuils du fabricant, injecter les fuites sur émulateur sec puis refaire après essais environnementaux. Contrôler l’absence de reprise vidéo et d’image périmée après défaut. Enregistrer courant, oscillogrammes et révision dans le registre.

## 4. Reproduire

Depuis ce dossier, utiliser deux répertoires temporaires neufs. Le premier reconstruit le témoin. Le second reconstruit le tracé retenu. Les contrôles suivants lisent la copie publiée dans KiCad/Pilotage.

```bash
bash verifier.sh "$(mktemp -d)" --initial
bash verifier.sh "$(mktemp -d)"
python3 controle.py
python3 mesurer.py
python3 chemins.py
python3 enveloppes.py
blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py
```

Calculer les cinq fichiers .cir dans LTspice en mode batch puis exécuter python3 essais.py. Les 776 cas sont des calculs de sensibilité. Les essais sur produit restent indispensables.
