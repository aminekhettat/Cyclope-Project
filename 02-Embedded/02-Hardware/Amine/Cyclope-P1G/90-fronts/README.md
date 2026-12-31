# 90 · Quand le branchement USB peut-il perturber la marche ?

**Support de mesure proposé, sans autorisation de fabrication.** Le lot 90 conserve le verrou de principe de [88B](../88-impulsion/README.md) et écarte le chemin de retour du [lot 89](../89-polarisation/README.md). Il améliore le blocage sur montée rapide avec les paramètres initiaux. La conclusion change lorsque le gain de Q2 varie. Le critère décisif pour le prochain essai est la durée réelle du front de SYS aux bornes du convertisseur.

[Schéma principal](Principal.pdf) · [Verrou](Protege.pdf) · [KiCad principale](KiCad/Marge/Principal.kicad_pro) · [KiCad verrou](KiCad/Protege.kicad_pro) · [Assemblage](Cyclope-Fronts.blend) · [Feuille de mesure](mesures.csv)

## Lire les tensions

Le [TPS63802, section 6.5](https://www.ti.com/lit/ds/symlink/tps63802.pdf) spécifie des niveaux logiques à 0,40 V maximum et 1,20 V minimum. Les seuils de basculement statiques sont plus précis, de 1,07 à 1,13 V à la montée et de 0,97 à 1,03 V à la descente. Conserver les niveaux logiques comme marges de conception. Franchir brièvement un seuil ne démontre ni le démarrage ni l’arrêt du convertisseur. Son délai typique de démarrage ne garantit pas le filtrage des impulsions.

Le seuil montant minimal de sous-tension est 1,60 V. À la descente, la limite de 1,20 V concerne une sortie déjà établie à au moins 1,80 V. Une coupure qui passe sous ce seuil ne se traite donc pas comme un maintien à 1,35 V. Les modèles ne calculent pas V33. Comparer les acquisitions à la séquence réelle.

## Que change le lot 90 ?

|Élément|Modification|Conséquence attendue|
|---|---|---|
|R7 du verrou|330 Ω vers 150 Ω, [C25082](https://jlcpcb.com/partdetail/C25082)|Augmenter le niveau haut après D5. Mesurer aussi le courant de la sortie RUN pendant la décharge.|
|C4 du verrou et C41 de la principale|1 nF vers 330 pF C0G ±5 %, [C76965](https://jlcpcb.com/partdetail/C76965)|Évacuer plus vite la charge accumulée avant le retour de SYS. Sensibilité accrue au couplage parasite.|
|Commande INH|Reprise sur In4.Cu avec une via en pastille sur C42|La [distance avant vers S1](proximite.csv) passe de 0,103 à 0,240 mm. La valeur au dos est de 0,517 mm. Vérifier le remplissage et le recouvrement de la via avec le fabricant.|

R27 reste à 330 Ω en 0603, R43 à 22 Ω et C42 à 3,3 nF. Les deux codes modifiés étaient disponibles chez JLCPCB au [contrôle](catalogue.csv). La [liste consolidée](ensemble.csv) contient 208 positions d’achat et 66 codes. Les ERC et DRC avec parité sont vierges. La principale compte 323 vias et le verrou 103. Le [contrôle](controle.txt) retrouve les mêmes connexions électriques que 88B et limite les différences de pistes et vias au réseau INH. Blender retrouve les mêmes volumes nominaux. Ces contrôles ne qualifient ni les tolérances ni l’étanchéité.

## Comprendre l’effet des fils

![Tension minimale de EN en fonction de la pente de SYS et de la résistance de masse](maintien.svg)

Les [108 cas](pente.csv) imposent une excursion de SYS de 3,2 à 4,4 V puis le retour, avec 1 kΩ de fuite vers USB5. Les colonnes séparent la résistance de masse des autres conducteurs. Pour chaque case on retient le pire de trois réglages des autres conducteurs. Sur 108 cas, 22 passent sous 1,20 V et 18 sous 0,97 V. Les 54 cas à 20, 50 ou 100 µs restent au-dessus de 1,41 V. À 1 µs, même une masse à 30 mΩ ne suffit pas pour le modèle le plus sensible. Les deux coins font varier Q1 et Q2 conjointement. Il faut mesurer les deux composants pour attribuer l’effet à chacun.

Le [DMG1012T de Diodes](https://www.diodes.com/part/view/DMG1012T) indique une capacité d’entrée typique de 61 pF et un seuil maximal de 1 V. Les tensions et gains de modèle sont des hypothèses de sensibilité. Les modèles MOS de niveau 1 ne reproduisent pas les distributions de fabrication. LTspice avertit sur les dimensions conventionnelles de 1 µm des modèles simplifiés. Les deux bancs de prise utilisent 10 µm à rapport largeur sur longueur inchangé.

## Remplacer la pente imposée par une alimentation limitée

Les 42,1 µF nominaux de C5, C6, C7 et C102 demanderaient environ 50,5 A moyens pour gagner 1,2 V en 1 µs. Les [144 simulations de charge](reservoir.csv) utilisent une capacité effective de 25, 50 ou 100 % et une source limitée. Les valeurs 100 et 500 mA s’inspirent des modes USB du [BQ24074, section 9](https://www.ti.com/lit/ds/symlink/bq24074.pdf). Le modèle alloue ce courant à SYS et limite la décharge à 300 mA. Il ne modélise ni le partage interne avec la cellule ni le comportement transitoire réel du chargeur. Les durées ci-dessous mesurent 10 à 90 % de l’excursion. La figure emploie la durée totale imposée.

|Courant simulé|Durée minimale observée|EN minimum en marche|EN maximum au repos|
|---|---:|---:|---:|
|100 mA|126,36 µs|1,5227 V|0,2264 V|
|500 mA|23,71 µs|1,5200 V|0,2265 V|
|1 A|11,26 µs|1,5241 V|0,2266 V|
|2 A|5,53 µs|0,3276 V|0,2269 V|

Sous 2 A et 10,525 µF, une combinaison sur les six cas de marche passe sous le seuil bas. Les maxima et minima d’une ligne peuvent provenir de cas distincts. Un front anormal causé par un contact intermittent ou une alimentation déjà chargée reste à reproduire.

## Traçabilité des autres simulations

|Bancs|Constat|
|---|---|
|[Sélection](choix.csv), 4 × 240 cas|Chaque ligne regroupe quatre simulations de paramètres communs. Le premier essai utilise une fuite de 1 kΩ et une reprise en 1 µs. Les trois autres font varier les fils, les MOS et R7. Sur 240 lignes, 92 satisfont le blocage à 0,40 V. Aucune ne satisfait simultanément le maintien à 1,20 V au coin sensible. La configuration matérialisée garde R27 et R43 de 88B et limite le courant de pointe du cas de reprise à environ 71 mA. Les autres points constituent une exploration paramétrique.|
|[Reprise](reprise.csv) et [creux](creux.csv), 2 × 96 cas|EN reste sous 0,336 V dès 1,60 V de SYS dans les deux séries. Sur les paliers résiduels à 1,35 V, EN reste sous 0,122 V à partir de 900 µs. L’historique de V33 reste inconnu.|
|[Sensibilité numérique](finesse.csv), 54 cas|Sur une montée en 1 µs et un pas maximal de 0,25 ns, réduire le paramètre de gain de Q2 de 2 à 0,5 fait passer le maximum après 1,60 V de 0,330 à 2,193 V. Neuf cas dépassent 0,40 V et six franchissent 1,07 V. Le temps cumulé au-dessus de 1,20 V atteint 17 ns. Dès 5 µs, le maximum reste sous 0,140 V sur les points testés.|
|[Marche et arrêt](compact.csv), 200 cas|Sans défaut, EN atteint au moins 2,14 V à sec en marche. Après arrêt sous 1 kΩ, maximum inférieur à 0,116 V.|
|[Câble](coupure.csv), 64 cas et [défauts](panne.csv), 32 cas|Ouvrir EN seul sous fuite ne garantit toujours pas l’arrêt pendant la marche. R42 ouverte, EN peut rester à 4,384 V après arrêt. C42 court-circuitée, R27 dissipe environ 57,3 mW dans la fenêtre étudiée.|
|[Prise haute](prise.csv) et [prise sensible](prisebas.csv), 2 × 144 cas|Sur 36 cas de marche sans rupture par coin, le premier modèle conserve EN au-dessus de 1,20 V. Le second descend sous 0,97 V dans les 36 cas au front de 1 µs. Il faut relever la durée des impulsions et leur effet sur V33.|

## Protocole pour la séance de banc

1. Sur émulateur limité en courant et charge fictive, relever la configuration des deux cartes et vérifier les connexions J4 vers J1. Le fil 6 porte INH. Mesurer chaque conducteur en quatre fils, connectique comprise. Consigner les résultats et le modèle des sondes dans [mesures.csv](mesures.csv).
2. Sur la principale, déclencher sur TP10 pour USB5 puis TP13 pour SYS. Enregistrer TP41 INH, TP45 EN et TP5 V33 avec une même référence temporelle. Contrôler TP42 PG lors d’une seconde acquisition synchronisée. Mesurer séparément la différence de masse entre les cartes avec une sonde différentielle.
3. Produit arrêté, vérifier l’absence de montée de V33 sans appui au branchement, au retrait et après creux. Produit en marche, vérifier l’absence de perte de PG et de redémarrage. Conserver les formes d’onde, la bande passante et la capacité ajoutée à EN. Une impulsion de quelques dizaines de nanosecondes peut échapper à une acquisition lente.
4. Si SYS évolue en moins de 20 µs, reproduire la forme d’onde mesurée dans les simulations et comparer la réponse réelle de Q2. Pour les fronts plus lents, confirmer également les niveaux de commande aux extrêmes de température. Répéter après contraintes mécaniques et [essais ESD](../02-esd/README.md). Garder IN41, IN43 et IN44 ouverts jusqu’à vérification.

Rejouer les quatorze fichiers .cir dans LTspice 26 puis exécuter `bash verifier.sh` avec les outils du lot 86. Le [bilan numérique](bilan.txt) distingue 2 042 exécutions, y compris les échecs. Le script variante.py reconstruit les cartes à partir de 88B.
