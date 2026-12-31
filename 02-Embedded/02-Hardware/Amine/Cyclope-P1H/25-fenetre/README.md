# H25 · Surveiller V33 et différer le démarrage de l’ESP32-S3

**Décision de revue.** Conserver la condition de démarrage différé comme exigence de conception. Écarter pour l’instant la réalisation à deux TPS3808. Elle ajoute cinq poses, prend trop de place et peut laisser CHIP_PU haut après la sortie du domaine 3 V. Un défaut précoce disparu avant le premier démarrage peut encore être oublié. Aucun verrouillage intégral des défauts n’est démontré.

[Comparaison LTspice](bilan.txt) · [Schéma temporisé](temporise/Verrou.pdf) · [AMDEC](AMDEC.csv) · [H23](../23-kill/README.md) · [H24](../24-front/README.md)

## Architecture et exigences

Conserver le verrou H23 et R11 de 100 kΩ depuis PILOTE. U251 TPS3808G33 alimenté par SYS surveille V33. Sa sortie à drain ouvert rejoint PG et KILL. Tant que PG ou U251 est bas, U252 TPS3808G18 également alimenté par SYS maintient CHIP_PU bas. U252 surveille le nœud PG_KILL avec un seuil nominal de 1,67 V. Sa sortie à drain ouvert remonte uniquement vers V33 par R14. Le nœud PG_KILL reste isolé des GPIO. Les deux MR sont à SYS. C12 passe du réseau RC de CHIP_PU au découplage de U252.

Les trois conditions suivantes doivent être vraies ensemble.

1. Le [TPS3424](https://www.ti.com/lit/ds/symlink/tps3424.pdf) doit voir KILL haut avant son premier contrôle possible, 495 ms après qualification de la touche. Avec R251 de 100 kΩ vers SYS et 420 ms au pire pour U251, il reste moins de 75 ms pour monter V33, franchir le seuil avec hystérésis, valider PG et charger le nœud. La montée lente à 90 ms échoue sur un profil sur quatre.
2. Le processeur doit rester inhibé jusqu’au dernier contrôle possible, 605 ms. Avec un premier délai minimal de 180 ms, le délai minimal de U252 doit dépasser 425 ms sans créditer le temps de montée. L’option fixe 180 à 420 ms est insuffisante. Le cas exploratoire de 450 ms ne laisse que 25 ms de marge. Cette inégalité suppose les deux temporisations réarmées au départ. Vérifier la décharge des condensateurs et les cycles rapprochés.
3. En marche, une sous-tension détectée doit faire tomber KILL, inhiber CHIP_PU et couper le convertisseur dans un ordre sûr pour l’ESP et la caméra. H25 ne garantit pas cet ordre. Il faut également traiter la coupure de MCLK, RESETB et les retours des onze sorties DVP de H16, indépendamment du firmware.

## Résultats électriques

[TI TPS3808](https://www.ti.com/lit/ds/symlink/tps3808.pdf), tableaux 6.4 et 6.5 et §7.3.2. Le seuil descendant G33 de 3,07 V à ±1,5 % couvre 3,024 à 3,116 V. Avec 2,5 % d’hystérésis, le seuil montant pourrait atteindre environ 3,194 V. Il reste environ 25 mV face aux 3,219 V simulés dans un scénario H21. Il faut encore déduire chutes locales, ondulation et écarts de référence. Les deux circuits consomment ensemble typiquement 4,8 µA au point de fiche à 3,3 V, RESET relâché et CT ouvert. Le courant de veille avec RESET bas et CT câblé reste à mesurer.

[240 essais de séquencement](fenetre.csv), modèles comportementaux LTspice 26.2.1, origine à la montée de DEM. SYS imposé à 3,16 V. Modèle favorable de coupure définitive à la première détection hors masquage, sans réappui. KILL haut simulé à 2,844 V sous une charge de 2,225 µA. Le test démarre avec les compteurs déchargés. Les deux extrêmes de masquage et de délai U251 sont croisés avec cinq hypothèses U252. Les nombres de cas représentent des essais déterministes, sans estimation de probabilité.

|Scénario|Résultat|
|---|---|
|0 et 1, V33 valide à 5 ou 90 ms|20 départs sur 20 à 5 ms, 15 sur 20 à 90 ms|
|2 et 3, défaut de 10 ms à 100 ou 320 ms|15 puis 5 départs ultérieurs sur 20. Le défaut ne reste pas toujours mémorisé|
|4 à 6, défaut à 480, 590 ou 700 ms|Aucune autorisation finale. Certaines variantes courtes avaient déjà libéré le processeur|
|7, 9 et 11, chutes à 2,65 V pendant 10 ms ou 50 µs, ou à 3,04 V pendant 10 ms|60 coupures sur 60 au seuil nominal|
|8 et 10, creux de 2 µs ou de 3,10 V|40 autorisations finales sur 40. Le filtrage ou le seuil laisse passer ces perturbations|

Avec U252 à 180 ms, 22 des 48 scénarios autorisent un démarrage pendant le masquage. Pour 450, 620 et 1 940 ms, aucun des 144 scénarios ne le fait. Certains essais inhibent totalement le démarrage. La grille de séquencement simplifie la réponse de U252 à la baisse. Elle ne modélise ni les PMIC ni un redémarrage interne de l’ESP sur creux court.

[108 chutes](chuteH25.csv). V33 passe de 3,3 à 2,7 V sur 20 µs à 10 ms. La marge vaut l’instant de franchissement de 3 V moins l’instant où CHIP_PU tombe sous 25 % de V33. U251 et U252 sont chacun représentés par un délai de 20 µs, PG par 14 µs. Ces valeurs ne bornent pas tous les profils de surcommande. Le banc isole le reset, sans action en retour de la coupure de EN.

|Voie|Retards|Pire marge|
|---|---|---|
|0, U251 ou PG puis U252|20 sur 36|−36,93 µs|
|1, propagation de U252 supposée nulle|20 sur 36|−16,89 µs|
|2, ordre de coupure disponible dès le début de la pente puis U252|6 sur 36|−10,77 µs|

Il faut donc anticiper une extinction volontaire avant de couper EN. Pour une panne soudaine, déterminer le temps de maintien réel au point de charge et mesurer le temps de réaction sur le rail le plus rapide.

## Vérification avec modèle constructeur

Le [modèle TI SLIM038](https://www.ti.com/lit/zip/SLIM038) concerne le G01 réglable. Le fichier PSpice original est [refusé par LTspice](incompatibilite.txt). [L’adaptateur](modele.py) vérifie le SHA-256 et retire neuf diagnostics constants dont la condition est fausse. Aucun seuil du modèle n’est changé. Le journal conserve les avertissements de géométrie des MOS de niveau 1 et les reprises de convergence par Gmin. Le stimulus est mis à l’échelle de 405 mV. Les trois [mesures](tiH25.csv) donnent 19,993 ms CT ouvert, 299,334 ms avec 100 kΩ vers SYS et 1 213,43 ms avec 220 nF à la masse.

Le dernier point est proche des 1 258 ms typiques calculés par la formule TI. Les bornes de 620 à 1 440 ms publiées pour 180 nF ne constituent pas une garantie à 220 nF. Confirmer la capacité effective sous polarisation, la décharge de CT et les tolérances sur température. La référence G01 C19653 était sans stock au relevé. Les seuils des deux versions fixes et la temporisation de la chaîne complète n’ont pas été simulés avec des modèles de ces références.

## Nomenclature et intégration

[Catalogue horodaté](catalogue.csv). Relevés JLCPCB de 26 746 [G33](https://jlcpcb.com/partdetail/C43698), 6 395 [G18](https://jlcpcb.com/partdetail/C129330) et 1 052 686 [220 nF Samsung](https://jlcpcb.com/partdetail/C21120). Le 0603 est évalué pour limiter la perte de capacité, à comparer sous polarisation au Yageo C326836 en 0402 déjà présent au catalogue. Le MAX811T H22 libère automatiquement sa sortie. Le montage H24 est plus compact mais expose MR et KILL aux surtensions.

|Bloc seul|Codes / poses|Rectangle indicatif mm²|Pièces USD|
|---|---|---|---|
|H23|14 / 18|141,03|2,0121 à 3,0336|
|[H25 fixe](fixe/Verrou.pdf)|16 / 25|248,95|2,7142 à 4,2974|
|[H25 temporisé](temporise/Verrou.pdf)|17 / 25|248,95|2,7171 à 4,3039|

R14 et C12 sont repris du produit. Le solde est de cinq poses de plus pour Ac ou B, soit 121 pièces avant autres corrections. Les trois nouveaux codes du témoin temporisé portent Ac à 49 et B à 53 si tous les autres codes restent présents. La surface est celle du placement exploratoire. Elle ne démontre aucun jeu mécanique sur la monocarte.

KiCad 9.0.8, 92 broches vérifiées par variante. [ERC](temporise/erc.rpt) sans anomalie, [DRC et parité](temporise/drc.rpt) sans écart géométrique à 0,15 mm ni erreur de parité. 63 connexions non routées par projection, code 5. Six écarts à [0,20 mm](temporise/drc-020.rpt) sur U83. Quatre couches, 19 passifs 0402 et 0603. Aucune validation complète de fabrication, de CAO ou sur prototype.

## Reproduire

Depuis H25, lancer python3 modele.py chemin_vers_SLIM038.zip dossier_calcul. Copier les trois .cir dans ce dossier et lancer LTspice -b sur chacun. Rapatrier les .log en normalisant les chemins et fins de ligne, puis lancer python3 controle.py > bilan.txt et python3 kicad.py. Conserver catalogue.csv pour reproduire les prix. Les CSV des essais emploient les unités SI.
