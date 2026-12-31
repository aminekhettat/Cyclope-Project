# 45 · Entrée USB-C et alimentation protégée

**Décision de revue** — Conserver ce [routage KiCad](KiCad/Entree/Principal.kicad_pro) comme base de travail. Ne pas l’envoyer en fabrication. Il reste 17 connexions ouvertes, dont CC2 et la commande GATE. Une prise réversible et une inhibition de charge sur défaut ne sont donc pas encore démontrées.

## Suivre le courant sur la carte

1. J1 reçoit le 5 V sur A4, A9, B4 et B9. USB5 alimente la TVS U5, C36 et l’entrée 5 de U2. Le réseau RC relie R40 à C40. Ce dernier absorbe une partie de l’oscillation du câble. Il est en série avec R40, hors trajet continu.
2. VBUS quitte la broche 6 de U2 vers C101 et le chargeur U101.13. Deux dérivations desservent la surveillance thermique et R117. La piste de 0,10 mm sur In4 ne dessert que R117 de 47 kΩ, soit environ 112 µA à 5,25 V si sa seconde borne est à zéro. Les nouvelles pistes de puissance font 0,24 mm. Les déplacements de PG_N, GATE, RUN_EN, UART_RX et du retour de masse sont décrits dans [la liste des ajouts](liaisons.txt).
3. [ERC](Entree-erc.rpt), [DRC et parité](Entree-drc.rpt) sous KiCad 9.0.8 donnent zéro violation géométrique ou de parité. Six connexions rétablies par rapport au lot 44. Le [contrôle de brochage](controle.py) vérifie explicitement les trois réseaux. Le [bilan cuivre](reseaux.csv) additionne toutes les branches, soit 31,04 mm sur USB5, 7,44 mm sur RC et 42,13 mm sur VBUS. Ces longueurs cumulées ne s’ajoutent pas en série dans le modèle.
4. Aucun changement de [nomenclature](ensemble.csv). Le [montage Blender](Cyclope-Entree.blend) reproduit uniquement le contact prévu entre U4 et la réserve thermique dans le test d’intersection des faces. Le contrôle ne mesure pas la dissipation.

## Simulation de l’insertion

Le [banc amont](cable45.cir) complète le [lot 17](../17-entree/README.md) par un modèle localisé de cuivre. Câble de 0,1 à 2 µH et de 0,1 à 0,5 Ω, fronts de 50 ns ou 5 µs, capacités à 35 ou 100 %, U2 ouvert. La TVS est un écrêteur simplifié avec coude à 27,6 V. Le courant de la source est limité uniquement par le circuit modélisé. Les pics constituent un essai de sensibilité.

|Source|Pic sur U2|Courant crête câble|Énergie maximale R40 sur 30 µs|Cas au-dessus de 23 V|Cas hors pente|
|---|---:|---:|---:|---:|---:|
|5,25 V|7,16 V|12,75 A|65,84 µJ|0/48|0/48|
|9 V, défaut|12,27 V|21,86 A|193,48 µJ|0/48|0/48|
|20 V, défaut|27,27 V|48,58 A|955,46 µJ|15/48|3/48|

Les maxima des [144 exécutions](cable45.csv) peuvent provenir de cas différents. Le [TPS25947, §6](https://www.ti.com/lit/ds/symlink/tps25947.pdf) recommande au plus 23 V, avec 28 V en maximum absolu et 100/10 V/µs en montée/descente. À 20 V, la marge simulée au maximum absolu tombe sous 0,73 V. Aucun essai de ce banc ne démontre la tenue à une salve ESD selon IEC 61000-4-2. La [TVS2200](https://www.ti.com/lit/ds/symlink/tvs2200.pdf) doit être évaluée avec son retour de masse, son inductance de connexion et le courant réel.

### Hypothèses à contrôler sur coupon

R = ρ × longueur / (largeur × épaisseur). Avec ρ = 17,2 nΩ·m et 0,24 mm de large, 35 µm externes donnent environ 2,05 mΩ/mm et 15 µm internes 4,78 mΩ/mm. Un via de 1 mm sur 0,15 mm de diamètre avec 20 µm de métallisation ajoute environ 1,8 mΩ par traversée complète. Une liaison interne de 4 mm avec deux vias vaut ainsi environ 23 mΩ. Hypothèses de calcul à confirmer par le fabricant.

Le banc alloue 15 + 23 + 23 mΩ entre prise et U2, 31 mΩ pour RC et 28 mΩ entre U2 et chargeur. Il fait varier ces estimations et les inductances de 3 à 6 nH par section avec un facteur commun de 0,5 ou 1,5. L’entrée de 30 pF est présumée. Les modèles ne couvrent ni la dispersion indépendante des parasites ni les contacts de la seconde orientation. Exiger une extraction après gel du cuivre. Évaluer un rapprochement de C36 et U2 pour raccourcir la boucle.

## Simulation en charge

Le [second banc](chute45.cir) impose un courant constant avec U2 déjà passant. Les valeurs 28,2 et 45 mΩ viennent de mesures spécifiées à 3 A chez TI et servent de scénarios à charge réduite. La résistance du câble inclut le retour. Le modèle ne simule ni la coupure de U2, ni la boucle de réduction du courant du chargeur.

|Source|Minimum à 100 mA|Minimum à 500 mA|Cas sous 4,63 V à 500 mA|
|---|---:|---:|---:|
|4,75 V|4,680 V|4,409 V|10/12|
|5,00 V|4,930 V|4,659 V|0/12|
|5,25 V|5,180 V|4,909 V|0/12|

Sur les [72 cas](chute45.csv), la chute maximale prise vers chargeur est de 89,7 mV. Le [BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf) peut réduire le courant à partir de 4,35 à 4,63 V en mode USB. Même à 5 V, il ne reste que 29 mV de marge dans le pire cas étudié. Avec 4,75 V et 0,5 Ω de câble, le câble seul perd 250 mV à 500 mA. Il faut donc accepter une charge ralentie et tester la remontée de cet état à l’utilisateur. Conserver la limite basse tant que le droit de tirer davantage de courant reste inconnu.

## Vérification avant libération

- Maintenir IN4 ouvert. Vérifier la courbe impulsionnelle de R40, la répétition des insertions et le court-circuit de C40 sur émulateur protégé, hors port. Le fusible U2 est en aval de cette branche.
- Maintenir IN8 ouvert. Sur [285 vias](vias.csv), 63 ont leur centre sur une plage. Sous U2.6, la marge nominale trou-bord de plage est de 75 µm. Faire confirmer le dépôt de cuivre, le [remplissage POFV](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv) et le surcoût des perçages de 0,15 mm selon les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/). Contrôler particulièrement les joints de J1 et U2.
- Mesurer simultanément J1, U2.5, U2.6 et U101.13. Vérifier débranchement, charge à batterie basse, CTN, retour d’énergie, défaut de câble et absence d’allumage. Compléter les [essais ESD](../02-esd/README.md) sur assemblage fermé.

## Reproduction

Dans ce dossier, lancer les deux fichiers .cir sous LTspice en mode batch puis python3 essais.py. Pour reconstruire le cuivre dans un répertoire neuf depuis le lot 44, utiliser les commandes ci-dessous. Les scripts de contrôle suivants lisent le projet archivé. Le routeur expérimental compiler.sh et base.py a servi à la recherche de passages. La reconstruction utilise les coordonnées retenues après contrôle manuel.

```bash
d=$(mktemp -d)
bash verifier.sh "$d"
python3 controle.py
python3 mesurer.py
python3 enveloppes.py
blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py
```
