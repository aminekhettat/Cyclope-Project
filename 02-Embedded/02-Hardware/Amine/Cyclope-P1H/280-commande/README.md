# H280 · Reprise du cœur après perte du 3,3 V

**Conserver H227 comme témoin. Aucune résistance ajoutée.** Il reste assez de charge sur C155 pour dépasser le critère interne de 100 mV si le régulateur est réactivé. Un rappel de 10 kΩ sur EN_CORE peut écouler des fuites. Il ne domine pas un niveau haut activement imposé. L’existence et la durée d’une telle impulsion restent à vérifier.

## Ce que commande réellement R153

La [lecture KiCad sur copie](Broches.csv) retrouve 166 emplacements, quatre couches et les contacts de sept réseaux vérifiés contre H154. Sur H227, R153 de 4,7 kΩ relie **REQ_D** à la masse entre GPIO41 et U301.9. U301.8 attaque **EN_CORE** vers U153.3, U109.2, U601.1 et TP29. Cette ligne ne possède aucun rappel discret. Ne pas transposer les valeurs de variantes historiques à cette sortie. R151 et R152 de 10 kΩ sont également du côté des demandes.

La [porte SN74HCS08](https://www.ti.com/lit/ds/symlink/sn74hcs08.pdf#page=4) est spécifiée à partir de 2 V. Un reset maintenu bas inhibe les trois demandes quand la porte fonctionne normalement. Pendant une rampe en dessous de 2 V, la modéliser comme un circuit ouvert ou comme une source active décrit deux risques distincts. Le [TLV755P, pages 6 et 14](https://www.ti.com/lit/ds/symlink/tlv755p.pdf#page=6) donne 0,3 V pour le niveau bas et 1 V pour le niveau haut de EN. Sa décharge dépend aussi de l’alimentation. Ne pas attribuer à U153 le rappel intelligent des [TPS22917, page 15](https://www.ti.com/lit/ds/symlink/tps22917.pdf#page=15) de U151 et U152. La résistance de 1 MΩ de la macro TI ne garantit aucune valeur physique.

## Sensibilité de DVDD à une commande parasite

Le [banc de reprise](Reprise.cir) part des [valeurs H278](../278-perte-v33/Mesures.csv) à 3,99 ms de la perte rapide. La tension de sortie est initialisée à zéro. V33 remonte en 10 µs et reste à 1,5 V. Une source indépendante impose sur EN_CORE une impulsion de 1,2 V à partir de 20 µs. Les deux fronts durent 10 ns. La commande est une hypothèse de défaut. Aucun modèle de U301 ne prédit cette forme.

| État initial | Sans impulsion | 5 µs | 20 µs | 100 µs |
|---|---:|---:|---:|---:|
| C155 de 0,47 µF à 2,827 V | < 0,01 mV | 15,08 mV | 66,08 mV | 360,64 mV |
| C155 de 1 µF à 2,861 V | < 0,01 mV | 15,09 mV | 66,29 mV | 363,39 mV |
| Même réserve de 1 µF, V33 maintenu à zéro | < 0,01 mV | 15,09 mV | 66,29 mV | 363,39 mV |

Ces [maxima simulés au module](Mesures.csv) concernent 1,1 µF sur carte, 1 µF au module et 10 kΩ de charge. Le scénario à V33 nul isole l’effet de la réserve avec une commande imposée extérieurement. Les quatre témoins sans précharge restent sous 1,45 V à l’entrée au début de la sollicitation. Leur absence de réveil ne constitue pas une garantie. Les 100 mV de [H277](../277-rearmement/README.md) sont un critère d’arrêt interne. Aucune activité vidéo ne se déduit de ces tensions.

### Anomalie du modèle de régulateur

Le [banc de contrôle](Charge.cir) insère deux sources de 0 V, divise par deux le pas maximal et resserre la tolérance. Entre 20 et 120 µs, les deux [bilans de charge](Transfert.csv) mesurent 0,622 et 0,691 µC à l’entrée pour 0,760 et 0,765 µC à la sortie. Les sommes de courants externes reproduisent chaque intégrale à moins de 1 nC. La sortie fournit **22,15 % et 10,83 % de plus** que l’entrée du modèle. La macro comportementale ne convient donc pas à la détermination du courant inverse, de la réserve nécessaire ou d’une durée sûre d’impulsion. Les pics indiquent une sensibilité. Cette réserve méthodologique s’applique aussi au courant simulé dans [H278](../278-perte-v33/README.md).

Le [calcul indépendant](Reserve.csv) impose un transfert à courant constant et conserve la charge. Pour atteindre 0,1 V en 100 µs avec 2,1 µF en parallèle sur 10 kΩ, il faut 2,105 mA, soit 0,2105 µC. Même en conservant 2 V sur VIN et en retirant 10 µA de fuite pendant 100 µs, les réserves sont de 0,388 et 0,860 µC. La disponibilité de cette charge ne prouve pas sa transmission. Mesurer les deux courants et la tension au capteur pendant la perte et la reprise.

## Couplage réel du tracé et sensibilité des rappels

Les [402 segments sélectionnés](Cartes.csv) sont identiques sur H227, V1 et V2. La [lecture de proximité](Voisins.csv) et le [contrôle indépendant](Sections.csv) identifient sur In2 environ 19,29 mm de EN_CORE à moins de 0,30 mm de GPIO13, 12,54 mm de SDA et 11,78 mm de EN_A. L’écart minimal de 0,11 mm avec GPIO13 et SDA est conservé dans les calculs. SDA est le bus du PMIC, distinct de SIO_D.

Le [calcul de champ](champs.py) reprend [H258](../258-inhibition/README.md) et accepte les deux largeurs différentes de la paire SDA. Il vérifie la symétrie par échange des conducteurs. Écart maximal de 0,105 % entre les deux maillages fins. Le [total estimé](Total.csv) pour les trois voisins dominants est de 1,217 à 2,227 pF suivant la distance au plan et la permittivité supposées. L’assimilation au jeu minimal sur toute la longueur, les retours idéalisés, les recouvrements et l’addition de paires isolées limitent la fidélité physique.

Dans les [480 calculs RC](Parasites.csv), le front simultané de 3,3 V est un essai sévère distinct du plateau de reprise à 1,5 V. La simultanéité réelle de ces trois fronts reste inconnue. Avec 10 pF de charge, 2,227 pF de couplage et un front de 1 ns, le pic vaut 0,296 V pour une sortie basse de 50 Ω, 0,599 V sous 10 kΩ seuls. La durée au-dessus de 0,3 V atteint 85 ns dans le second cas. À 5 pF sous 10 kΩ, le pic atteint 1,010 V et reste au-dessus de 1 V pendant environ 0,71 ns. Aucune équivalence avec l’impulsion de 100 µs ne peut être établie. Les [20 contrôles LTspice](Accord.csv) reproduisent les valeurs à la fin du front à 28 µV près.

| Rappel candidat | Injection continue admissible à 0,3 V | Tension à 20 µA | Courant à 3,3 V au pire |
|---|---:|---:|---:|
| 4,7 kΩ | 63,2 µA | 95 mV | 709 µA |
| 10 kΩ | 29,7 µA | 202 mV | 333 µA |
| 47 kΩ | 6,3 µA | 949 mV | 71 µA |

[Hypothèses](Polarisation.csv) de ±1 % et tension sans limitation par les protections. Les deux premières valeurs existent déjà sur la carte. Une sortie à 1,2 V sous 50 Ω maintiendrait encore 1,187 V avec 4,7 kΩ. Ne pas ajouter de composant avant de caractériser la source du défaut. Ne pas déplacer R153, nécessaire sur REQ_D.

## Critères et reproduction

Pendant les paliers sous 2 V, vérifier au banc autorisé EN_CORE sur TP29 par rapport à U153.2, VIN_D, DVDD au module, ESP_EN, REQ_D, EN_A et EN_IO. Documenter la charge de la sonde, la température, la cadence et la phase des lignes voisines. Exiger EN_CORE bas et aucune remontée des rails après qualification. Si une sortie active est constatée, faire arbitrer une inhibition matérielle indépendante. Maintenir le défaut mémorisé et la succession des contrôles aval. [AMDEC](AMDEC.csv) ouverte.

Sous environnement jetable à basse priorité, exécuter dans le dossier les commandes suivantes. Les lanceurs conservent les journaux existants.

```bash
python3 lecture.py extraction /usr/bin/python3 extraire.py
python3 cpu.py segments python3 geometrie.py
python3 cpu.py capacite python3 champs.py
python3 cpu.py generation python3 generer.py
python3 lancer.py
python3 cpu.py bilan python3 bilan.py
python3 cpu.py rappel python3 rappel.py
python3 lancer_rappel.py
python3 lecture.py recoupe python3 rappel.py
python3 cpu.py transfert python3 charges.py
python3 lancer_charge.py
python3 cpu.py comparaison python3 charges.py
python3 cpu.py reserve python3 reserve.py
```

[Journal de calcul](ChargeCPU.csv) et [relecture](ChargeLecture.csv). L’hypothèse initiale de pistes identiques a échoué sur SDA. Une collision de nom entre la fonction logarithme et le journal LTspice a interrompu le premier contrôle de polarisation. Les deux calculs ont été corrigés et rejoués. Journaux [reprise](Reprise.txt), [charge](Charge.txt) et [rappels](Rappel.txt).
