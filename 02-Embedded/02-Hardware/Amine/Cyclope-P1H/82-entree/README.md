# H82 · Protection entre la prise et le fusible électronique

**Décision** — conserver la P1E comme témoin. Aucune variante étudiée ne justifie une modification du schéma ou un routage. Pour la suite, caractériser la source et choisir une protection dont les entrées de commande restent qualifiées pendant le défaut. Une TVS de tension plus élevée change le risque sur D5 et laisse les ponts de U2 exposés.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Essais à réaliser](essais.csv) · [Catalogue JLCPCB](catalogue.csv) · [Contrôles KiCad](kicad.csv)

## 1. Tenue de la chaîne

Sur le [témoin KiCad](usb.csv), la prise alimente directement D5, C36, les deux ponts et IN. Seule la sortie de U2 alimente VBUS de l’AXP2101. Les défauts 9 et 20 V servent à départager les variantes. Le produit demande du 5 V.

|Protection|Tension de service|Prix catalogue indicatif USD|Limite|
|---|---:|---:|---|
|[TPD1E10B06](https://www.ti.com/lit/ds/symlink/tpd1e10b06.pdf) C48260, D5 actuelle|5,5 V|0,0574 à 0,0793|Pas de garantie pour une surtension maintenue à 9 V. Conserver D3 et D4 dans leur étude CC séparée|
|[TVS1800](https://www.ti.com/lit/ds/symlink/tvs1800.pdf) C2649846|18 V|0,2212 à 0,4637|Hors domaine à 20 V|
|[TVS2200](https://www.ti.com/lit/ds/symlink/tvs2200.pdf) C523793|22 V|0,9814 à 1,8907|À 40 A sur 8/20 µs sous prépolarisation et à 125 °C, le maximum de 28,35 V excède 28 V. Ce point catalogue ne définit pas la sollicitation réelle du produit|

Les cinq références consultées figuraient en stock lors du relevé. Remplacer D5 seule par la TVS2200 ajouterait une référence, aucune pièce et environ 0,92 à 1,81 USD en comparant les bornes homologues. La TVS2200 annonce 400 nA maximum à 85 °C sous 22 V. Le chemin USB sans câble dépend aussi du blocage inverse de U2. Aucun gain d’autonomie démontré.

Le [TPS259474L, sections 6.1 et 6.3](https://www.ti.com/lit/ds/symlink/tps25947.pdf) admet au maximum absolu 28 V sur IN, 6,5 V sur EN/UVLO et OVLO, 100 V/µs en montée et 10 V/µs en descente sur IN. En fonctionnement recommandé, les plafonds respectifs sont 23 V, 5 V et 1,5 V. Avec les ponts 24,9/10 kΩ et [10,2/2,94 kΩ H79](../79-vbus/README.md), 20 V continus donnent 5,73 et 4,47 V. EN atteint 6,5 V à 22,685 V nominaux, avant le début d’avalanche à 1 mA de la TVS2200, donné entre 24,6 et 27,6 V. Une ouverture de U2 ne déconnecte pas les ponts.

Clarifier avec TI la tenue des entrées en défaut et l’application de sa recommandation de rappel de 350 kΩ au minimum à ce montage diviseur. À 100 nA de fuite, 350 kΩ en tête déplacent le seuil ramené à la prise de 35 mV. La marge basse H79 sur 5,25 V vaut seulement 7,6 mV. Une simple multiplication des résistances est exclue sans nouvelle analyse. Une limitation commune aux deux ponts doit aussi rester sûre en cas de panne qui masquerait la surtension.

## 2. Simulation avant mise sous tension de la charge

[Modèle TI SLVMCD8](https://www.ti.com/lit/zip/SLVMCD8) chiffré pour PSpice. LTspice et ngspice utilisent une hypothèse explicite de conduction positive à 25,9 V puis 50 mΩ. La fiche donne 30 mΩ typiques sur une partie de l’onde de courant. La droite simplifiée ne borne pas le composant. Aucun modèle de conduction aval de U2, aucun crédit de limitation de courant de la source. Les courants calculés quantifient la demande du réseau passif.

- [Banc câble](cableH82.cir). Source de 0,12 Ω, liaison de 0,1 à 2 µH, C36 effectif de 20 à 264 nF, ESR de 20 mΩ et ESL de 1 nH, entrées de 5 pF supposées. Retour imposé à 5 V après 32 µs. Les minima négatifs de ce banc sans diode directe signalent une limite du modèle.
- [288 cas ngspice](bilan.csv). À 5,5 V sur 100 ns sans amortissement ajouté, le pic atteint 10,81 V et 10 cas sur 12 sortent des limites de pente. Avec 2,2 Ω en série dans la branche C36, il reste 9,35 V et trois cas hors pente. À 20 V sur 100 ns, neuf cas sur douze dépassent au moins une des bornes positives IN, C36, UV ou OV avec 2,2 Ω. Les maxima par colonne peuvent provenir de cas différents.
- [31 traces LTspice terminées](lt.csv). Le premier calcul a stagné après ces cas sans amortissement. [Écart maximal de pic](ecarts.csv) de 31 mV avec ngspice. Les pentes instantanées divergent fortement au changement de régime du modèle idéal. Les verdicts sur pente restent des alertes à mesurer.
- [Douze cas LTspice Gear](coins.csv) à 220 nF, 1 Ω, fronts de 100 ns, trois seuils d’avalanche. À 5,25 V et 2 µH, IN monte à 8,28 V. À 20 V et 2 µH, EN atteint 7,09 à 7,93 V. Le processus a été signalé tué après écriture du journal. Les six mesures comportent chacune les douze lignes et la durée finale figure dans le [journal](coinsH82.log). Une nouvelle exécution propre reste souhaitable.
- [144 variantes et cas complémentaires](filtre.csv) avec 105 pF fixes sur la TVS, branche négative hypothétique de 0,8 V et 30 mΩ, et option 47 nF au plus près de IN. Les 105 pF sont une valeur typique sous polarisation. Sur les [18 combinaisons](tri.csv), seule la branche 1 µF effectif et 4,7 Ω sans 47 nF maintient EN sous 6,5 V dans les quatre défauts. Pic de 5,480 V à 5,25 V, courant de 1,061 A et charge positive intégrée de 5,261 µC au plus durant les 31 premières µs. Le franchissement du seuil OV ne prouve pas une coupure, la réponse temporelle de U2 reste à vérifier. À 20 V, deux cas sur quatre dépassent une pente admissible et la résistance dissipe jusqu’à 0,303 mJ par cycle. Un passage à 1 µF exigerait de requalifier le retrait [H80](../80-reprise/README.md), le courant USB et la tenue impulsionnelle du boîtier.

Aucun de ces fronts ne constitue une décharge IEC 61000-4-2 ou un essai de surtension IEC 61000-4-5. Les essais produit restent ouverts.

## 3. Implantation et reproduction

[3 721 positions](zone.csv) sur la face B du témoin. Gabarit carré provisoire de 2,90 mm pour le boîtier DRV de 2 × 2 mm. Au centre D5, recouvrement de 0,625 mm avec la boîte englobante de D3. Premier déplacement libre sur grille de 0,1 mm à 0,806 mm du centre, avec 0,045 mm de réserve seulement. Le calcul utilise un contour rectangulaire extérieur et ignore pistes, vias et découpes. Vérifier les broches 1 à 3 et la plage thermique à la masse, 4 à 6 sur IN. Aucune empreinte validée. La P1E garde dix erreurs ERC de broches non connectées sur U1, zéro erreur DRC, aucune liaison déclarée ouverte et zéro divergence schéma-carte.

Rejouer les deux fichiers .cir avec LTspice 26.2.1 en mode batch dans un dossier de travail. Pour le premier banc conserver le RAW double précision et son journal ensemble. Les scripts ngspice 45.2 utilisent NumPy et un dossier temporaire dédié. Le contrôle livré porte sur les exports figés. Les scripts de recalcul écrasent les CSV, à lancer sur copie.

```sh
python3 controle.py
/usr/bin/python3 zone.py
/usr/bin/python3 ../80-reprise/broches.py
python3 ../80-reprise/kcontrole.py
python3 croise.py "$(mktemp -d)"
python3 filtre.py "$(mktemp -d)"
python3 traces.py "$DOSSIER_LT" lt.csv
```
