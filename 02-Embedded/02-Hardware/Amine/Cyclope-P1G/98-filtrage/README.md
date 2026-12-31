# 98 · Distinguer une recharge normale d’une surintensité durable

**Décision.** Retenir le filtre pour la prochaine étude sur émulateur. Il évite les faux déclenchements observés au [lot 97](../97-surintensite/README.md) et retarde la détection. Le court-circuit de C4 rend la protection aveugle. La commande reste sensible aux fuites et la récupération après coupure dépend de la perte de SYS. Ces limites interdisent de retenir ce montage pour la fabrication du produit.

![Exemple mesuré par LTspice sur une fuite de 100 ohms](mesure.svg)

## Lire la courbe

La trace bleue mesure la chute sur R1. À 24 ms, une fuite de 100 Ω impose près de 32 mV. La trace orange est la tension différentielle entre PLUS et MOINS à l’entrée du comparateur. La charge de C4 ralentit son évolution. Une fois le seuil dépassé pendant le délai du modèle, l’alerte est mémorisée et U2 coupe. La sortie se décharge par QOD en sens inverse à travers R1. Dans ce cas précis, le délai de détection est de 2,698 ms. Les limites du modèle sont détaillées ci-dessous.

## Modifications et vérifications KiCad

Ouvrir le [schéma](Depart.pdf), le [projet](KiCad/Depart.kicad_pro), le [rendu de la carte nue](Cuivre.png) et la [nomenclature](nomenclature.csv). Les contacts J1 à J6 gardent le rôle défini au lot 97. Le coupon passe à 30 × 22 mm. Il faut encore étudier l’intégration avant le départ du faisceau dans le produit.

- R7 et R8 valent chacune 68 Ω, [C25131](https://jlcpcb.com/partdetail/C25131). C4 vaut 10 µF, [C15850](https://jlcpcb.com/partdetail/C15850). La constante de temps nominale sans charge est (68 + 68) × 10 µF = 1,36 ms. Les pistes partent séparément des plages de R1. PLUS et MOINS restent sur la face avant et mesurent 5,235 et 4,863 mm.
- C3 passe de 470 nF à 1 µF, [C52923](https://jlcpcb.com/partdetail/C52923), pour que le comparateur soit prêt avant la première activation possible de U2. La plage simulée de capacité effective est de 0,40 à 1,10 µF. Vérifier la dispersion, la polarisation et le vieillissement.
- La carte conserve deux couches, 16 vias de 0,6/0,3 mm et des règles de largeur et d’isolement de 0,15 mm. Les [contrôles de brochage et de coût](controle.txt), [ERC](erc.rpt), [DRC et parité](drc.rpt) passent. Les douze codes pour quatorze positions ont été [relevés disponibles chez JLCPCB](catalogue.csv), entre 0,929 et 1,397 USD pour le jeu de pièces seul. Le coupon et ses points de mesure ne figurent pas dans la nomenclature du produit.

## Résultats des 640 simulations

|Banc et données|Conditions|Résultat|
|---|---|---|
|[Témoin](temoin.csv) et [deux alimentations](domaines.csv), 128 cas chacun|Huit durées de transition de SYS entre 1 et 500 µs, avec et sans bouton, deux tensions, deux capacités et deux jeux de paramètres|Le témoin sans filtre reproduit 32 coupures au démarrage puis 2 parmi les 96 survivants. Le coupon 98 termine les 128 cas sans coupure.|
|[Défauts en marche](verrou.csv), 168 cas|Défaut injecté à 24 ms et supprimé à 43 ms, SYS reste présent|À 100 Ω, 3 alarmes sur 24 après 1 ms et 24 sur 24 après 5 ms, toujours mémorisées à 55 ms. À 150 Ω, 18 sur 24 à 5 ms. À 1 kΩ, aucune.|
|[Commande](commande.csv), 120 cas|Alerte imposée et fuite sur ON vers SYS ou la masse|Sans fuite, ON reste sous 0,288 V pendant la première milliseconde et passe au-dessus de 1,061 V avant le défaut. Avec 100 kΩ, 12 cas sur 24 ne garantissent plus le niveau bas sur alerte.|
|[Défaut avant alimentation](amorce.csv), 96 cas|Panne 0 intact, 1 C4 ouvert, 2 C4 court-circuité, 3 shunt contourné|Intact, 8 détections sur 8 pour chacune des valeurs 50 mΩ et 100 Ω, aucune sur 8 sans défaut. C4 ouvert, 2 faux déclenchements sur 8. C4 court-circuité ou R1 contourné, aucune détection des deux défauts.|

La colonne rapide correspond à 25 ms et trip à 29 ms dans verrou.csv. Dans domaines.csv et temoin.csv, trip reste à 25 ms. Q est le défaut mémorisé par U1. Il ne représente pas la commande RUN de la caméra. Le [bilan](bilan.txt) distingue ces états des tensions de sortie.

## Limites et contrôles à poursuivre

La [fiche INA300, § 7.4.3](https://www.ti.com/lit/ds/symlink/ina300.pdf) décrit l’effet des résistances d’entrée sur la mesure. L’impédance différentielle de 10 kΩ est une approximation de sensibilité, avec une atténuation nominale de 1,34 % et un seuil rapporté au shunt proche de 25,14 mA. Les autres hypothèses suivent le lot 97. Le modèle représente une durée de dépassement continue au lieu de dix fenêtres moyennées. Les capacités C4 testées sont de 7 et 11 µF. La tension de SYS est imposée, sans effondrement dû au chargeur. Le [TPS22919](https://www.ti.com/lit/ds/symlink/tps22919.pdf) est représenté par une rampe et une limite simplifiée. Aucune preuve de tenue thermique ou de protection de cellule ne découle de ce calcul.

Pour la fuite de 100 Ω, le maximum d’énergie simulé sur 19 ms atteint 275 µJ contre 27 µJ sur le témoin précédent dont plusieurs cas ne démarraient pas. Relever simultanément le courant, les tensions de R1 et C4, ON, ALERTE et les températures locales. Contrôler aussi les autres chemins vers le verrou, notamment MR_N, INH et EN. Vérifier la tenue au court-circuit permanent du filtre et la récupération volontaire avec l’alimentation toujours présente. Aucune mise sous tension sur cellule ou utilisation portée. IN53, IN55 et IN56 restent ouverts.

## Reproduction

Lancer les cinq .cir depuis ce répertoire dans LTspice 26.2.1 en mode batch. Exécuter `bash verifier.sh` avec KiCad 9.0.8 et Python 3 avec NumPy puis `python3 figure.py verrou98.raw`. Le script de tracé lit les échantillons bruts et identifie le cas 21 par ses paramètres. Le témoin et le modèle à deux domaines partagent les mêmes résistances série et paramètres de solveur. La rampe interne y continue à croître après saturation, avec une sortie plafonnée par SYS, ce qui évite une discontinuité de calcul inutile. Les mesures retenues proviennent exclusivement des séries terminées.
