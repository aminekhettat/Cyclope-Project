# H74 · Masse complète et diffuseur thermique

**M50 est bloquant.** Le propriétaire fixe la masse maximale à **50,00 g, pince comprise**, dans la configuration la plus lourde. Les 35 combinaisons dépassent ce plafond quand on cumule les hypothèses hautes. Il manque en particulier les masses maximales garanties du pack, de la caméra et du PCBA. Les résultats restent des estimations de dimensionnement.

[Comparatif interactif hors ligne](comparatif.html) · [Détail des 525 postes](postes.csv) · [Bilan des 35 combinaisons](bilan.csv) · [Allocations proposées](allocations.csv) · [Gabarit Blender](X55-M50.blend) · [AMDEC](AMDEC.csv) · [Réception X5.5](fiche.csv)

## 1. Choix proposé pour une maquette

Essayer la plaque **25 × 13 × 0,30 mm** avec retour, cale diélectrique et deux films de pâte isolante. Garder la plaque 32 × 16 × 0,50 comme témoin. La variante compacte rapproche le budget de la cible sans retirer l’isolation. Elle améliore aussi la distance calculée à l’antenne. L’aluminium seul ne suffit pas à résorber l’excédent. Conserver X5.5 comme gabarit d’étude, avec les réserves de [H72](../72-wroom/README.md). Aucune validation de coque ou de port.

Masses en grammes avec le même contenu fonctionnel H68 et le WROOM imposé. La colonne marge déduit 0,10 g pour la mesure. La colonne plafonds utilise une seconde hypothèse de maîtrise des lots détaillée en section 3.

| Contour | Coque hors pince en mm | Plaque de référence nominal / haut | Compacte nominal / haut | Tolérance cumulée compacte | Marge haute compacte | Somme des plafonds proposés, compacte |
|---|---|---:|---:|---:|---:|---:|
| H70 | 100 × 29 × 16 | 44,45 / 54,17 | 43,82 / 53,42 | 9,60 | −3,52 | 48,19 |
| X0 | 100 × 29 × 16 | 44,67 / 54,46 | 44,04 / 53,71 | 9,67 | −3,81 | 48,19 |
| X2.5 | 102,5 × 29,8 × 16,4 | 45,27 / 55,20 | 44,64 / 54,44 | 9,80 | −4,54 | 48,70 |
| X3 | 103 × 30 × 17 | 45,53 / 55,51 | 44,90 / 54,75 | 9,86 | −4,85 | 48,97 |
| X5 | 105 × 30 × 17 | 45,79 / 55,83 | 45,16 / 55,07 | 9,92 | −5,17 | 49,15 |
| X5.5 | 105,5 × 30 × 17 | 45,85 / 55,91 | 45,22 / 55,15 | 9,93 | −5,25 | 49,19 |
| X6 | 106 × 30 × 17 | 45,92 / 55,99 | 45,29 / 55,23 | 9,95 | −5,33 | 49,24 |

Le contour H70 inclut le décrochement du WROOM. Les volumes plus petits restent soumis aux conflits de montage et de routage H72. Passer de X5.5 à X3 économise seulement 0,40 g dans le scénario haut compact, avec 87,86 mm² de réserve de placement perdue.

## 2. Origine et portée des masses

- **Pack.** [LiPol LP112442](https://www.lipolbattery.com/LiPo-Battery-1000mAh%2B.html) donne 1 250 mAh et 11 × 24 × 42 mm. Aucune valeur maximale de masse identifiée. Le [pack 1 200 mAh Adafruit](https://www.adafruit.com/product/258) de 23 g donne un ordre de grandeur sur un autre format. Hypothèses internes de 24 et 27 g incluant protection, enveloppe et sonde, hors faisceau. Aucun engagement de fournisseur. Si le sous-traitant livre la masse avec faisceau, la comparer à la somme des deux budgets sans la compter deux fois.
- **Caméra et électronique.** La [fiche IADIY](https://www.iadiy.com/image/catalog/IADIY/products/camera-module/fpc-dvp-camera-sensor-module/DCM3M120M7/fpc-dvp-camera-sensor-module-DCM3M120M7.pdf) ne suffit pas à clore la masse caméra avec nappe et objectif. [TME](https://www.tme.eu/en/details/esp32s3-wrm1-16r8/iot-wifi-bluetooth-modules/espressif/esp32-s3-wroom-1-n16r8/) donne un poids brut de 2,148 g pour le WROOM. Valeur indicative. Les autres composants, connecteurs, soudures, joints et accessoires utilisent les allocations provisoires du [modèle](masse.py). Inclure D9, tous les boutons, adhésifs, membrane et éventuels ponts peuplés sur la configuration la plus lourde.
- **PCB nu.** Surfaces H72 en mm². Épaisseur totale de 1,00 puis 1,10 mm, cuivre équivalent de 0,105 mm à 65 % puis 0,120 mm à 100 % retiré de l’épaisseur diélectrique. Densités de calcul FR4 1,85 et 1,95, cuivre 8,96 g/cm³. Extension de 0,20 mm par bord dans le cas haut, sans soustraire les trous. Forfait 0,07 puis 0,15 g pour finition, métallisation et encres. Remplacer par empilement fournisseur, couverture cuivre après routage et pesée.
- **Coque.** Les [deux scènes](Integration.csv) donnent par maillage fermé 9 107 mm³ de coque et 1 044 de pince, hors axe et ressort. La différence de deux pavés, parois de 1 mm et ouvertures USB et optique, retrouve ces volumes de coque au format initial. Corps extrapolé aux autres tailles. [EOS PA 2200](https://www.eos.info/polymer-solutions/polymer-materials/multipurpose) à 0,93 g/cm³ comme hypothèse nominale. Cas haut de 1 g/cm³, parois 1,10 mm, +0,20 par dimension externe, aucun crédit de découpe. Pince haute à +12 % de volume et 0,50 g de quincaillerie. Le cas haut de masse peut aussi enfreindre la limite dimensionnelle. Recontrôler les deux séparément. Évaluer humidité, traitement de surface et étanchéité du PA12.
- **Aluminium et interface.** Densité nominale 2,70 g/cm³, haute 2,73. Retour compris, sans double comptage du pli. Longueur, largeur et profondeur du retour majorées de 0,10 mm, tôle de 0,03 mm. L’interface de la compacte occupe 15 × 12,5 mm. Cale de 1 mm à 2,4 g/cm³ et 0,10 mm total de pâte à 2,5. Bornes exploratoires de 1,35 et 0,15 mm, densités 3 et 3,2. Ces bornes de quantité ne spécifient pas un empilage mécanique admissible. Ajuster au jeu H20 et contrôler le débordement.

## 3. Comment ramener X5.5 sous la limite

| Poste, g | Nominal | Haut estimé | Plafond à obtenir |
|---|---:|---:|---:|
| Pack protégé et sonde | 24,00 | 27,00 | 24,00 |
| Faisceau et fiche mobile | 0,42 | 0,65 | 0,55 |
| Caméra, objectif, nappe | 1,60 | 2,40 | 1,90 |
| PCBA, boutons et prises | 6,58 | 8,62 | 7,90 |
| Coque | 9,37 | 11,43 | 10,51 |
| Pince, axe et ressort | 1,22 | 1,67 | 1,50 |
| Fixations et maintien interne | 0,45 | 0,80 | 0,60 |
| Joints, membranes et guides | 0,55 | 0,95 | 0,70 |
| Colles et finition | 0,20 | 0,40 | 0,30 |
| Métal, cale et pâte | 0,83 | 1,22 | 1,23 |
| **Total avant mesure** | **45,22** | **55,15** | **49,19** |

Sommes avant arrondis. Dans le cas haut initial, le pack hors faisceau devrait peser au plus 21,749 g. La maîtrise simultanée des autres postes relève ce seuil à 24,71 g. Viser 24 g maximum sur le pack et 24,55 g avec câble. Le plafond de coque suppose de borner la densité à 0,96 et la paroi à 1,05 mm maximum en gardant 1 mm nominal. Assurer la rigidité et les jeux aux deux extrêmes. Les autres plafonds sont des objectifs de sélection et de contrôle. Ils doivent tous être vérifiés. **49,19 + 0,10 = 49,29 g, marge conditionnelle de 0,71 g.**

## 4. Compromis thermique et antenne

[280 calculs LTspice](temperatures.csv), sept contours, cinq montages, charge ou port, air à 25 ou 35 °C, contact ajusté ou lame d’air de 0,35 mm. Réseau A de H06 adapté à la nouvelle surface, aux masses et longueurs de conduction. Vérification croisée avec H20 à 0,003 °C près sur quatre témoins. Puissance interne de 0,614 W au porté et 0,544 W en charge. Ces calculs comparent des hypothèses et n’intègrent ni calibration sur tête ni validation des limites de sécurité. Les mesures sont à deux heures, pas des pics garantis.

| X5.5 à 35 °C, porté, interface ajustée | Masse nominale thermique | Blindage | Point local | Côté peau | Cellule |
|---|---:|---:|---:|---:|---:|
| Sans diffuseur ni interface | 0 g | 58,24 | 41,63 | 43,19 | 44,68 |
| 32 × 16 × 0,50 | 1,46 g | 51,62 | 45,55 | 42,23 | 43,66 |
| 32 × 16 × 0,30 | 1,13 g | 51,88 | 45,13 | 42,29 | 43,75 |
| 25 × 13 × 0,50 | 1,04 g | 51,95 | 45,66 | 42,16 | 43,50 |
| 25 × 13 × 0,30 | 0,83 g | 52,23 | 45,23 | 42,23 | 43,59 |

La compacte économise 0,634 g sur le montage de référence. Elle réduit le blindage de 6,00 °C par rapport au témoin sans diffuseur, avec un point local plus chaud de 3,60 °C. Un vide supplémentaire de 0,35 mm amène le blindage à 54,97 °C. La cible de travail H06 de 37,35 °C côté peau reste dépassée à 35 °C. Avant validation, réduire la puissance moyenne, qualifier la détection et la coupure thermique et refaire les essais de contact, deux positions et charge. Vérifier la déformation de la tôle mince.

Le [gabarit séparé](X55-M50.blend) conserve le WROOM et matérialise la pince, la cale, deux films et le retour. Le [contrôle Blender](jeux.csv) trouve 5,90 mm entre l’antenne RFQ et la plaque, 13,50 au début du pack et 15,50 à la poche. La distance d’antenne reste inférieure à la recommandation étudiée en H20. L’assemblage doit passer les essais radio en coque fermée. Les fils, fixations détaillées et tolérances de pliage restent à intégrer.

## 5. Recette et reproduction

Copier [la fiche X5.5 compacte](fiche.csv) avant remplissage. Pour chaque lot, relever les maxima contractuels incluant toutes les tolérances, tracer les certificats, peser le produit fini avec pince et finition après conditionnement dans les deux orientations de montage. Identifier la balance, l’étalonnage et l’incertitude. Proposition de réserve métrologique de 0,10 g. Refuser toute preuve absente, tout plafond dépassé sans réallocation approuvée ou toute masse maximale augmentée de son incertitude au-delà de 50,00 g. Contrôler les justificatifs manuellement même si le calcul passe. Exécuter `python3 -B reception.py chemin_de_la_copie.csv`.

Depuis une copie locale du dossier, avec Blender 5, Python 3 et Node.js, les commandes suivantes reproduisent les tableaux. Pour recalculer la thermique, lancer LTspice 26.2.1 en mode batch sur aluH74.cir après thermique.py et ramener le journal sous ce nom en UTF-8. La relecture seule utilise le journal fourni.

```bash
bash cao.sh "$DOSSIER_DES_SCENES"
python3 -B allocations.py
python3 -B thermique.py
python3 -B controle.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P variante.py
python3 -B reception.py --test
python3 -B vue.py
node verifier.js
```
