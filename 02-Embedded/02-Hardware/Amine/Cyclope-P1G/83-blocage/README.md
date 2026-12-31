# 83 · Maintenir EN à zéro pendant la charge

**Variante de banc F2, F5, F6 et F7.** Le pont conducteur étudié au [lot 82](../82-liaison/README.md) permettait à USB5 de commander le convertisseur à travers 1 kΩ. La présente carte baisse la tension continue mais laisse passer une pointe transitoire. Ne pas la retenir seule.

## Fonctionnement

Sur le [schéma](Verrou.pdf), suivre NRUN, la sortie complémentaire de la seconde bascule U2. À l’arrêt, NRUN est haut. Q1 conduit et dérive le courant vers la masse à travers R27. En marche, NRUN bas libère EN. Le chemin de marche par R7 reste inchangé. Le verrou 80 conserve son mécanisme d’annulation du geste et ses points communs de défaillance.

|Ajout|Rôle et limite|
|---|---|
|Q1, [DMN2056U-7](https://jlcpcb.com/partdetail/C332302), SOT-23|La [fiche Diodes Incorporated, p. 3](https://www.ic-components.com/files/bb/DMN2056U-7.pdf) indique 45 mΩ maximum à 2,5 V de grille, 3,1 A et 25 °C. La résistance à chaud et à faible courant reste à mesurer.|
|R27, 22 Ω, C25092|Limite la décharge des capacités. Avec un pont de 1 kΩ vers 5,25 V et Q1 passant, le diviseur idéal laisse environ 0,113 V.|
|R28, 4,7 kΩ, C25900|Limite l’appel de courant sur NRUN. À 2,9 V, le courant initial théorique vaut environ 0,62 mA. Contrôler aussi les fronts sur U8 et le retour de la bascule.|
|R29, 100 kΩ, C25741|Définit la grille si R28 se coupe. La sécurité complémentaire est alors perdue. Le diviseur consomme environ 27 µA à 2,8 V en veille, soit 0,64 mAh par jour.|

[Catalogue](catalogue.csv) et [ensemble des cartes](ensemble.csv) comptent 203 positions achetées, 62 références distinctes. Les quatre pièces existent au relevé JLCPCB. Seul Q1 introduit une nouvelle référence.

## Vérification électrique

Les critères de lecture sont ceux du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf), au plus 0,4 V pour zéro et au moins 1,2 V pour un. Entre les deux, l’état reste indéterminé. Les traces proviennent de modèles équivalents, sans simulation du démarrage interne du convertisseur. Les sources logiques imposent RUN et NRUN. Le modèle MOS de niveau 1 est une approximation à capacités fixes, pas un modèle fabricant. Les [208 calculs résumés](bilan.txt) ne suffisent donc pas à valider le produit.

- [96 essais comparés au lot 82](bloc.csv). Avec une fuite de 1 kΩ, la pointe à l’arrêt passe de 2,220 à 0,609 V. À 115 µs la tension reste sous 0,133 V. Même sans ce pont, le décalage entre les masses porte le pic à 0,498 V et le minimum à −0,492 V. Il faut filtrer au plus près de U3 et revoir le retour de masse.
- [112 essais de séquence](depart.csv). Cas 0, verrou déjà alimenté. Cas 1, montée simultanée. Cas 2, grille commandée 90 µs après le début du branchement. Le pont de 1 kΩ laisse alors EN au-dessus de 1,2 V pendant jusqu’à 91,21 µs. Cas 3 et 4, R28 ou fil EN ouverts, la protection est perdue. Cas 5, Q1 en court-circuit, la marche devient impossible à sec. Cas 6, masse décalée de 250 mV. Un pont de 100 Ω dépasse la capacité de protection retenue.

## Intégration et reproduction

Le [verrou KiCad](KiCad/Protege.kicad_pro) garde les positions, les six fils et le contour de 41 × 20 × 0,8 mm du lot 80. Le routage passe de 101 à 104 vias et de 643,72 à 671,69 mm de pistes. Après comparaison de trois tracés, R29 a été déplacée pour dégager le volume de R8 puis la carte a été routée à nouveau. L’écart SAFE vers AON en face avant vaut 0,229 mm, contre 0,250 mm sur le témoin. [Voisinage](voisinage.csv) hors plans. La [maquette](Cyclope-Blocage.blend) reprend le faisceau 82 et vérifie les intersections des quatre nouveaux volumes.

Rejouer les deux .cir sous LTspice 26 et lancer `bash verifier.sh` avec KiCad 9, Python, pcbnew, Shapely et Blender 5. Les contrôles portent sur les [broches et cartes](controle.txt), l’ERC, la parité et le DRC. Au banc avec courant limité, relever VGS, NRUN, EN, SYS et les deux masses. Vérifier la priorité d’arrêt après coupure de R28, fil EN ouvert et défaut de masse. Ne pas clôturer IN1, IN34 ou IN37.
