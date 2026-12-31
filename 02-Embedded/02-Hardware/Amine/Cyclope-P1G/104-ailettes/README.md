# 104 · Faut-il nervurer la coque côté extérieur ?

**Conserver la [coque lisse 95](../95-faisceau/Banc90.blend) pour les essais.** À 35 °C, le meilleur gain prévu pour le profil le plus économe est de 0,39 °C dans la combinaison la plus chaude. Si l’échange d’air est faible, la même modification augmente la température de 0,07 °C. Le bénéfice ne justifie pas encore 3 mm d’épaisseur supplémentaire ni deux pièces différentes selon le côté porté.

## Maquettes mécaniques

|Orientation de la face externe|Assemblage de comparaison|Pièce seule fusionnée, STL en mm|
|---|---|---|
|+Y avec fixation B en −Y|[Nervures A](NervuresA.blend)|[Corps](NervuresA.stl)|
|−Y avec fixation A en +Y|[Nervures B](NervuresB.blend)|[Couvercle](NervuresB.stl)|

Ne monter qu’une des deux pièces nervurées à la fois sur un mannequin. Dans Blender, les douze nervures restent modifiables séparément. Chaque nervure fait 1,2 mm de large sur 22 mm de haut avec un pas de 4 mm, un arrondi de 0,28 mm et une pénétration de construction de 0,10 mm dans la paroi. La largeur de coque passe de 18 à 21 mm hors fixation. Le volume net ajouté vaut 935 mm³ et la surface exposée supplémentaire 1 632 mm². Aucune ouverture traversante ajoutée. Ni l’étanchéité du joint, ni la tenue des nervures à l’arrachement, ni le confort ne sont démontrés.

Le [contrôle STL](controle.txt) retrouve des arêtes appariées et des dimensions cohérentes après union booléenne. Le test Blender recherche les intersections de surfaces avec les maillages visibles hors fixation. Les deux patins commencent à X = 54 mm, après la dernière nervure à X = 49,6 mm. Les cartes principale et verrou du lot 90, touches 21 et sondes 67 restent inchangées. Les [contrôles KiCad](essais/) portent sur ces quatre modèles, avec vérification des connexions et de la parité des schémas. La proximité de matière supplémentaire devant l’antenne exige un essai radio si l’étude est poursuivie.

## Essai thermique sur deux heures

Le [banc LTspice](nervures104.cir) reprend les équivalences du [lot 69](../69-cadrage/README.md). Un volt représente un degré Celsius et un ampère un watt. Le scénario suppose que la puissance moyenne du pack à 3,7 V finit en chaleur. Les pertes de la cellule dépendent de la moyenne des carrés du courant. Le reste est injecté sur la carte. Pour évaluer la marge disponible, la simulation laisse fonctionner le montage même au-delà du seuil de coupure. Aucune inhibition de sécurité sur matériel n’est proposée.

Sur les 1 056 mm² de la zone traitée, le modèle multiplie la surface développée par un facteur effectif de 0,30, 0,60 ou 1. Il représente ensemble la conduction dans les nervures et les échanges réduits entre elles. Le seuil d’équilibre géométrique vaut 1 056 / (1 056 + 1 632) ≈ 0,393. Le facteur réel doit être mesuré. La capacité ajoutée repose sur une hypothèse de 1,5 J par cm³ et par kelvin. Le modèle thermique global ne distingue pas les écarts locaux entre les deux côtés.

|Profil|Images/s|Capture et émission en ms|Repos en mA|Courant moyen en mA|Pic sur coque lisse à 35 °C, pire des quatre configurations|
|---|---:|---|---:|---:|---:|
|0|5|15 et 8|5|32,225|37,57 °C|
|1|5|15 et 8|20|45,5|38,63 °C|
|2|5|40 et 20|20|86|41,85 °C|
|3|10|40 et 20|20|152|47,11 °C|
|4|5|80 et 80|20|212|51,87 °C|

Les [240 cas simulés](profils.csv) croisent cinq profils hypothétiques, trois ambiances, deux échanges globaux de 8 et 13 W/(m²·K), deux couplages de support de 20 et 80 K/W et quatre versions. La [synthèse](bilan.txt) donne les extrêmes à 35 °C. L’énergie demandée en Wh ne prouve pas l’autonomie réelle. Vérifier la capacité utilisable, le vieillissement et la tension sous charge.

## Décision pour l’équipe embarquée

À 35 °C avec 8 ms de transmission à 320 mA, un repos à 5 mA et une phase de capture à 200 mA, le temps disponible par image à 5 images/s pour rester sous 37,35 °C est d’environ **12,2 ms sur coque lisse**. Il atteint 14,0 ms avec un facteur de 0,60. À 10 images/s, la coque lisse ne laisse aucune marge dans le cas le plus chaud. Avec la limite basse simulée de 35,56 °C de la [sonde 67](../67-plages/README.md), même le profil à 5 images/s ne dispose plus de marge. 42 °C reste un repère de conception provisoire. Ne pas relever le seuil sur ces seuls calculs.

Le [tableau des limites](limites.csv) est obtenu en séparant les contributions de puissance de la carte et de la batterie à partir des profils 0 et 4. Le script contrôle les trois autres profils à 0,002 °C près puis retient le minimum des temps admissibles. L’extrapolation du maximum de deux températures peut changer si le point le plus chaud se déplace. Mesurer en priorité le courant entre deux images, la durée de capture et de recadrage 640 × 640 dans l’ESP32-S3, les retransmissions et les températures sur les deux flancs. Refaire les mêmes essais en inversant le montage. M1 et MC1 restent ouverts.

## Reproduction

Depuis ce dossier, lancer `bash verifier.sh` avec Blender 5, KiCad 9 et Python 3. Le script régénère les maquettes, les STL et le circuit, puis lit le journal fourni. Pour une nouvelle simulation, exécuter nervures104.cir en mode batch avec LTspice 26.2.1 et relancer `python3 bilan.py >bilan.txt`. Les profils de la coque lisse sont comparés aux cas homologues du lot 69.
