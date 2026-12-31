# 52 · Retour des protections USB et marge de tension

**Retenir la variante 52B pour l’étude.** Les trois vias supplémentaires réduisent la longueur de retour de D1 et de U5. Aucune plage de D1 ne partage de perçage avec le condensateur d’entrée du chargeur. Le couple TVS2200 et TPS259474L reste à revoir avant fabrication. Ne pas connecter de cellule ni de module caméra.

[Projet 52B](KiCad/Separes/Principal.kicad_pro) · [Schéma](Schema52B.pdf) · [Assemblage](Cyclope-Separes.blend) · [Points de test](Points.html) · [Composants](ensemble.csv) · [Résultats](bilan.txt)

## 1. De l’exigence à la décision

|Fonction|Critère étudié|Décision|
|---|---|---|
|F1 et F5|Tenue de l’entrée de U2 et maintien de l’inhibition de charge|IN16 ouvert. Vérifier la tension à la broche 5 de U2, le courant, la pente et la température.|
|F7 et F8|Aucun réveil lors d’un branchement ou d’une décharge|Enregistrer EN et les rails en système complet, verrou et câble inclus. ES1 et ES2 ouverts.|
|F9|Acheminer le courant des diodes vers le plan avec peu d’inductance|Raccourcir la liaison de D1 sans partager la traversée de C101. ES4 ouvert.|
|F3, F4 et F6|Retour vidéo fiable et géométrie conservée|Contrôler la fraîcheur de l’image, la reprise après incident et les joints après vieillissement. ES3 et ES5 ouverts.|

Le [plan VE1 à VE4](../02-esd/README.md) utilise [IEC 61000-4-2:2025](https://webstore.iec.ch/en/publication/68954) comme méthode d’immunité du produit. Le laboratoire doit établir les niveaux, dispositions, décharges, polarités, répétitions et critères applicables. Correspondance de révisions pour ES1, la TVS de puissance historique D5 s’appelle désormais U5. D1 et D2 restent sur les données, D3 et D4 sur CC.

## 2. Comparer les retours sur le cuivre réel de la CAO

|Paramètre|[P1G-51](../51-continuite/README.md)|[P1G-52](KiCad/Retours/Principal.kicad_pro)|[P1G-52B](KiCad/Separes/Principal.kicad_pro)|
|---|---:|---:|---:|
|Vias totaux / en plage|299 / 72|302 / 75|302 / 74|
|D1.2 vers perçage, mm|1,099|0*|0,880|
|D2.2 vers perçage, mm|0,836|0,836|0,836|
|U5.1 vers perçage, mm|1,620|0,912|0,912|
|U5.7 vers perçage, mm|1,379|0,450|0,450|
|Résistance locale de D1.2, mΩ|0,886|0*|0,802|
|Résistance locale de U5.1, mΩ|0,685|0,371|0,371|

Le [solveur](surface.py) utilise le cuivre B rempli, les pistes, les plages et les vias. Il impose des fûts équipotentiels et des bords isolants dans une fenêtre de 4 mm. Les [résultats](surface.csv) comparent les maillages de 25 et 15 µm. Le tableau utilise le second. Le trajet est une approximation à huit directions entre une injection de rayon 75 µm et le premier perçage accessible. Le calcul résistif à quatre voisins suppose 35 µm de cuivre à 20 °C. 0* indique le recouvrement des deux zones de calcul. L’impédance du fût, de la brasure et des plans demeure. D2 reçoit une seconde branche de masse. Sa baisse estimée de 0,533 à 0,514 mΩ est du même ordre que la sensibilité au maillage. Ne pas lui attribuer un gain ESD démontré.

[KiCad 52](Retours-drc.rpt) et [KiCad 52B](Separes-drc.rpt) passent ERC, DRC, continuité et parité. Les [chemins USB](chemins.csv) et les affectations restent inchangés. Sur 52B, GATE conserve 21,29 mm et le cumul UART_RX passe de 16,91 à 16,99 mm. La [liste des vias](vias.csv) montre une marge trou-bord minimale nominale de 75 µm. Les deux perçages de U5 demandent une validation du remplissage, de la planéité et du pochoir avec [JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/). Les corps simplifiés dans Blender restent à la même place.

## 3. Interpréter les 1 044 cas LTspice

**Décharges rapides, 576 cas.** Les [deux premiers tracés](retour52.csv) puis [52B](retour52b.csv) reçoivent un courant imposé sur une seule plage à la fois, aux deux polarités, avec 10, 20 ou 30 A en 1 ns. Sensibilités de 0,3 ou 0,7 nH/mm plus 0,3 ou 1,5 nH fixes et 1,5 mΩ pour le retour. Le rebond estimé sur D1 à 30 A passe de 18,99–68,18 V à 17,01–63,57 V sur 52B, et à 9,07–45,07 V sur 52. La répartition du courant, le boîtier, les diodes et le générateur réel sont absents. Ces nombres servent à classer des hypothèses et n’indiquent pas la tension appliquée à l’ESP32.

**Couplage vers le chargeur, 96 cas.** Sur 52, le perçage à X 114,95 et Y 69,95 mm traverse D1.2 et C101.2. Le [modèle simplifié](couplage52.cir) fait varier la fraction du courant traversant cette masse commune, avec 4,7 µF effectifs supposés sur les 10 µF nominaux. Dès 10 % de courant partagé, l’excursion maximale calculée atteint 2,17 V. La fraction réelle est inconnue. 52B évite le fût partagé. Elle conserve une masse commune, donc un couplage résiduel à mesurer.

**Surtension plus lente, 36 cas.** Dans les conditions de la fiche [TVS2200 §6](https://www.ti.com/lit/ds/symlink/tvs2200.pdf), l’écrêtage 8/20 µs peut atteindre 28 V à 40 A et 27 °C sans prépolarisation, et 28,35 V à 35 A et 125 °C avec prépolarisation au niveau VRWM. Le [TPS25947 §6.1](https://www.ti.com/lit/ds/symlink/tps25947.pdf) fixe 28 V comme maximum absolu et 23 V comme limite d’emploi. Les conditions de fiche diffèrent de l’usage USB 5 V. Le [banc de marge](marge52.cir) force une onde triangulaire approchée avec 30 mΩ dynamiques, 1 à 10 mΩ et 0,3 à 3 nH de retour. Pour les deux maxima de fiche, les six variantes à pleine amplitude de chaque groupe dépassent 28 V, jusqu’à 28,75 V. Ce test de sensibilité ne fixe aucune exigence de courant pour Cyclope. Choisir le domaine d’exposition, puis une protection avec marge garantie à la broche de U2. Rejouer aussi les défauts entretenus et le [branchement du câble](../45-entree/README.md). La tenue à une surtension lente et l’immunité électrostatique nécessitent des essais distincts.

**Régressions, 336 cas.** Les deux bancs UART de 36 cas donnent un retard maximal inférieur à 16 ns sous leurs hypothèses. Les 264 cas de [commande thermique](thermique52.csv) reprennent la longueur GATE commune aux deux variantes. Dans 4 cas sur 24 de fuite VBUS vers GATE, la charge reste autorisée en fin d’événement chaud selon le modèle. La position des pistes voisines et leur couplage ne sont pas représentés. Maintenir les contrôles de défauts du [lot 47](../47-inhibition/README.md).

## 4. Reproduire

Depuis ce dossier, le premier groupe reconstruit les deux versions sur copies. Le second contrôle les projets publiés. Les rapports géométriques détaillés, la carte des sondes et la dernière scène Blender visent 52B.

```bash
bash verifier.sh "$(mktemp -d)" Retours
bash verifier.sh "$(mktemp -d)" Separes
python3 controle.py
python3 mesurer.py
python3 chemins.py
python3 fabrication.py
python3 carte.py
python3 surface.py
python3 modele.py
python3 enveloppes.py
blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py
```

Calculer les sept fichiers .cir avec LTspice puis lancer python3 essais.py. Relever sur le produit les tensions différentielles locales, les états U401, EN et CE_N, le courant batterie et les défauts avant et après sollicitation. La validation IEC et la clôture des risques demandent les traces d’essais physiques.
