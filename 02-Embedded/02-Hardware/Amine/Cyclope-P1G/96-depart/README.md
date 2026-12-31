# 96 · Limiter le départ vers le verrou

**Variante d’étude.** Conserver la [paire 90 et le faisceau 95](../95-faisceau/README.md) comme référence comparative. La limitation de courant de U10 réduit l’énergie de certains défauts. Elle ne garantit pas la détection d’une fuite de 100 Ω. La broche de sélection est vulnérable à la contamination et le réarmement automatique reste à qualifier. Suspendre toute mise en fabrication et tout essai porté.

## Parcours de lecture

1. Dans le [schéma principal, page 4](Principal.pdf), suivre SYS depuis TP13. U10 relie A2 à A1. Le départ J4.1 s’appelle désormais SYS_V. [J1.1 du verrou](Protege.pdf) garde le nom local SYS. Mesurer des deux côtés de U10. Conserver INH en broche 6 et les deux sondes 10 kΩ. Voir [les 17 liaisons](cablage.csv).
2. Ouvrir la [carte à huit couches](KiCad/Marge/Principal.kicad_pro) et repérer U10 au bord de la face avant. La carte et le [verrou](KiCad/Protege.kicad_pro) conservent leurs contours. R301 garde son rôle de rappel de OE_N et sa valeur de 1,5 kΩ. Son passage de 0402 à 0201 libère la place pour C44. Vérifier la déviation de PB, le changement de via de BTN3 et la proximité entre les pistes SYS et SYS_V.
3. Examiner l’[assemblage](Cyclope-Depart.blend). Les trois volumes nouveaux ou déplacés passent le contrôle d’intersection nominal. Les [essais individuels](passage96b.csv) retrouvent les mêmes résultats que le lot 95, dont 20 contacts à ±0,50 mm. Les hauteurs de 0,6 mm pour U10, 0,7 mm pour C44 et 0,42 mm pour R301 sont des réserves de conception.

## Composants et fabrication

|Repère|Référence proposée|Justification et limite|
|---|---|---|
|U10|[TPS22946YZPR · C130053](https://jlcpcb.com/partdetail/C130053)|Interrupteur intégré, commande C2 sur SYS. OC en C1 sans supervision. L’état de la sortie ne remonte pas au téléphone.|
|C44|[CL05A225MQ5NSNC · C12530](https://jlcpcb.com/partdetail/C12530)|Découplage local de 2,2 µF, code déjà présent. Vérifier une capacité effective d’au moins 1 µF sous polarisation.|
|R301|[0201WMF1501TEE · C270361](https://jlcpcb.com/partdetail/C270361)|Remplace C25867 à valeur égale. Coût d’assemblage à confirmer.|

Les trois références étaient disponibles à la lecture des [fiches JLCPCB](catalogue.csv). U10 seul représente environ 2,45 à 3,61 USD hors assemblage. Les cinq cartes totalisent [210 positions et 68 codes](ensemble.csv). Le coût complet inclut les autres pièces et l’intégration.

Le [plan TI YZP0006](https://www.ti.com/lit/ds/symlink/tps22946.pdf) place A1 en haut à gauche en vue d’implantation. L’empreinte reprend le pas de 0,50 mm et les pastilles de diamètre 0,225 mm, masque ouvert à 0,325 mm, pâte en carré arrondi de 0,25 mm. Les [six mesures KiCad](billes.csv) donnent au minimum 0,1175 mm entre pastille et piste ou via d’un autre réseau en face avant. Les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/) imposent ENIG pour ce diamètre. Vérifier le traitement des vias remplis existants, les ouvertures de masque après préparation de fabrication et les [contrôles radiographiques](https://jlcpcb.com/capabilities/pcb-assembly-capabilities). La radiographie ne prouve pas l’isolement électrique de CL.

Le [contrôle de correspondance](controle.txt) retrouve 166 repères sur la carte et 323 vias. Le seul changement de réseau sur une broche existante est J4.1. Les contrôles [ERC](Principal-erc.rpt), [DRC et parité](Principal-drc.rpt) de la carte et du [verrou](Protege-drc.rpt) sont sans anomalie. La vérification automatique inclut les positions et connexions des six billes.

## Comprendre le défaut et les limites du calcul

La [fiche TI, sections 6 et 8](https://www.ti.com/lit/ds/symlink/tps22946.pdf) indique 28 à 60 mA à 3,3 V avec CL flottante, 375 à 685 mA pendant la fenêtre de démarrage de 8 ms dans ses conditions d’essai. B2 requiert une charge résistive supérieure à 10 MΩ et une capacité inférieure à 100 pF. Une contamination tirant CL vers le niveau haut au démarrage peut sélectionner une limite jusqu’à 230 mA à 3,3 V. Tester les deux polarités de fuite lors de la mise sous tension. CL est ensuite mémorisée.

Le [banc de défauts](defaut96.cir) compare 224 combinaisons. Les modes 0 à 3 représentent la liaison directe, deux limites à 28 et 60 mA, puis une lecture erronée à 230 mA. Le défaut apparaît en marche ou est déjà présent au démarrage. Deux jeux de résistances et de capacités sont associés aux tensions 3,2 et 4,4 V. L’extrapolation des paramètres de 3,3 V est une hypothèse. Le modèle retarde la limitation de 295 µs si la tension aval calculée descend sous les deux tiers de l’entrée, de 65,5 ms sinon. Il représente une ouverture et une reprise imposées. Il ignore les réactions du chargeur, la protection de la cellule, les autres charges et le repli thermique. Le témoin reste alimenté 80 ms, contrairement au [lot 95](../95-faisceau/README.md). Ne pas comparer directement leurs énergies.

|Défaut en marche|Sans U10|CL à 28 mA|CL à 60 mA|
|---|---:|---:|---:|
|Énergie maximale dans 50 mΩ sur 80 ms|1 707 mJ|1,11 mJ|1,11 mJ|
|Énergie maximale dans 1 Ω sur 80 ms|1 145 mJ|593 mJ|593 mJ|
|Courant maximal à 70 ms sous 100 Ω|44,55 mA|28 mA|44,42 mA|

Un défaut intermédiaire peut maintenir la tension au-dessus du seuil de court-circuit franc et passer par le détecteur lent. À 100 Ω, le courant peut même rester inférieur à la limite réelle. Les [résultats détaillés](defaut.csv) servent à comparer les mécanismes. Les pointes calculées avant la détection ne représentent pas la capacité physique du circuit. La charge du condensateur aval peut se déverser localement même lorsque U10 s’ouvre.

## Extinction, réarmement et insertion USB

Le [modèle logique](reprise96.cir) reprend les deux bascules du lot 80. La tension au verrou est imposée pendant 50 ou 95 ms. On observe Q, la mémoire logique de marche. Les deux seuils de 3,024 et 3,116 V encadrent approximativement les 3,07 V du [TPS3808G33](https://www.ti.com/lit/ds/symlink/tps3808.pdf) à ±1,5 %. Le modèle force l’effacement lorsque le seuil est franchi. Il ignore l’indétermination des sorties pendant une perte d’alimentation réelle.

|Geste|Résultat des [180 exécutions](reprise.csv)|
|---|---|
|0 · Aucun appui|0 activation sur 36|
|1 · Bouton maintenu dès le départ puis relâché|0 activation sur 36|
|2 · Appui terminé avant le creux|36 démarrages, 30 arrêts. Dans 6 cas, 3,08 V reste au-dessus du seuil de 3,024 V et Q reste haut.|
|3 · Creux pendant l’appui|6 démarrages sur 36, tous avec le même creux peu profond et le seuil bas.|
|4 · Appui normal sans incident|36 démarrages sur 36, y compris les répétitions témoins|

Le [banc de fronts](front96.cir) vérifie séparément le niveau électrique EN quand RUN est déjà haut. La résistance ajoutée vaut 0, 0,30 ou 0,55 Ω. Ce modèle traite U10 comme une résistance passante bidirectionnelle pendant les fronts. Le chemin de retour réel et la réaction de la limitation restent à mesurer. La charge équivalente de l’appui vaut 420 Ω. Le calcul inclut une fuite de 1 kΩ de USB5 vers EN. Chaque groupe compte 96 combinaisons.

|Résistance ajoutée|Courant statique maximal à 9 µs|Cas sous 1,2 V sur EN|Durée cumulée maximale sous 0,4 V|
|---|---:|---:|---:|
|0 Ω|8,584 mA|12|2,142 µs|
|0,30 Ω|8,577 mA|10|1,962 µs|
|0,55 Ω|8,571 mA|8|1,815 µs|

Le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) spécifie 1,2 V pour le niveau haut et 0,4 V pour le niveau bas. Une excursion sous 0,4 V présente un risque même avec Q stable. Le calcul des [durées](impulsions.csv) interpole les échantillons de EN. Il ne prouve pas une coupure de la sortie 3,3 V. Les pointes dépassent 60 mA dans 80 cas sur 96 par groupe. Les temps de détection dépassent la durée de plusieurs fronts. L’addition d’une résistance seule ne qualifie pas le circuit intégré.

**Décision à prendre sur coupon.** Mesurer ensemble SYS, SYS_V, le courant dans les deux sens, Q, EN et V33. Vérifier la réaction à une panne de CL, au réarmement pendant un appui et à une faute persistante jusqu’à désactivation. Après chaque panne, rechercher une reprise de la caméra sans nouveau geste. Contrôler le seuil réel à basse tension et la température des fils. Les simulations séparent les fonctions et laissent ouverts IN44, IN53 et IN54.

## Reproduire et vérifier

Lancer les trois fichiers .cir dans LTspice 26.2.1 en mode batch. Conserver les journaux et le fichier brut front96.raw. Depuis ce répertoire, exécuter `bash verifier.sh` avec KiCad 9.0.8, Blender 5.0.1 et Python 3, puis `python3 impulsions.py front96.raw` avec NumPy. Le [bilan](bilan.txt) comprend 692 exécutions. Un premier calcul a nécessité la montée progressive des conductances pour 28 points. Une estimation initiale des tensions par .nodeset a permis de recalculer les 224 cas par itération directe. Écart maximal sur la tension minimale de SYS entre les deux séries de 1,51 mV et sur l’énergie dans le défaut de 0,54 µJ. Vérifier les scénarios sur les [données de fronts](front.csv) avant d’interpréter un maximum. Les fiches JLCPCB locales peuvent être relues avec `python3 catalogue.py dossier` en utilisant le code composant comme nom de fichier.
