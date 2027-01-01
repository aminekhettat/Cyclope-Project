# H86 · Onze voies vidéo dans un seul traducteur

**Décision avant routage.** Garder la liaison directe [H85](../85-ov3660/README.md) comme témoin économique. À 2,716 V et 95 % d’excursion, il lui manque 19 mV au niveau haut. Le SN74AVC16T245DGVR constitue une option de laboratoire si les niveaux directs restent insuffisants. Aucun changement de schéma. Les seuils, les entrées flottantes et les défauts de rails exigent des preuves physiques.

[Exigences](exigences.md) · [Brochage](broches.csv) · [AMDEC](AMDEC.csv) · [Budget](budget.csv) · [Catalogue](catalogue.csv)

## Niveaux et isolation

Le [composant TI, §§6.3, 6.7 et figure 5-2](https://www.ti.com/lit/ds/symlink/sn74avc16t245.pdf) accepte 0 à 3,6 V en entrée. Cette variante utilise DVDD externe 1,5 V ±5 % pour VCCA afin d’abaisser les seuils et d’exploiter la plage de délai publiée. DOVDD reste à 2,8 V. VCCB suit le WROOM entre 3 et 3,6 V. Vérifier la disponibilité réelle du cœur externe sur le module caméra.

* Côté A, haut requis ≥1,024 V et bas ≤0,499 V. Avec les excursions supposées de 10 à 90 % sur 2,673 à 2,884 V, réserves statiques de 1,382 V et 0,210 V. Les niveaux à 2,8 V sous charge restent à garantir par le fournisseur.
* Côté B, à ±100 µA, VOH ≥ VCCB − 0,2 V et VOL ≤0,2 V. Avec masse et alimentation communes, marge minimale de 550 mV dans les deux états. Réévaluer avec différences de potentiel et bruit.
* DIR sur VCCA, cinq entrées inutilisées à la masse, sorties associées libres. OE actifs bas reliés ensemble et rappelés par 10 kΩ à VCCA. Prévoir une commande drain ouvert indépendante qualifiée, encore à allouer. Vérifier la tenue avant firmware. Les entrées restent actives même lorsque les sorties sont inhibées.
* À un rail nul, vérifier l’isolement et le courant Ioff de ±5 µA par broche dans les conditions TI. La zone intermédiaire des rampes et les quatre commandes SCCB, RESETB et PWDN restent critiques. H85 trouve encore 132 mV sur V33 dans son modèle avec vidéo isolée. Interdire toute validation par OE seul.

## LTspice 26.2.1

Le [modèle IBIS TI SCEM451](https://www.ti.com/lit/zip/SCEM451) fournit les parasites du DGV vérifiés sur les 48 broches, C_comp à 1,5 V, les pentes et la résistance locale des sorties à 3,3 V. Modèle linéarisé sans clamps non linéaires, diaphonie ni rebond de masse. Les tensions extrêmes sont des alertes. Les deux côtés sont simulés séparément. Chaque demi-parcours ajoute 3 ps/mm de longueur témoin H85. Les trois jeux de paramètres combinent plusieurs variations sans couvrir toutes leurs permutations.

|Cas|DOVDD / VCCB en V|Z en Ω|Vol nappe en ps|Charge B en pF|Source A en Ω / front en ns|
|---|---|---|---|---|---|
|0|2,8 / 3,3|55|126|10|35 / 1|
|1|2,673 / 3|40|468|15|65 / 2|
|2|2,884 / 3,6|70|126|8|20 / 0,6|

[264 mesures](courbes.csv) sur 231 nœuds et [bilan](bilan.csv). Sans amortissement en B, une ligne au nominal et onze au cas rapide dépassent la fenêtre de tri −0,3 à VCCB + 0,3 V. Avec 22 ou 47 Ω en sortie, aucune alerte B dans ces cas. Commencer à 22 Ω pour limiter le retard. Cette résistance ne corrige pas la nappe en amont.

[110 mesures complémentaires](drive.csv) et [sensibilité de la source](source.csv) au cas rapide. À 20 Ω, les onze voies franchissent plusieurs fois les seuils, avec −0,717 à 3,601 V. À 35 Ω, minimum −0,190 V. À 47, 65 et 85 Ω, les tensions restent entre 0 et 3,6 V sans franchissement multiple. Ces valeurs représentent l’impédance totale hypothétique au capteur. Ne pas ajouter 47 Ω au récepteur sur cette base.

[Temps restant](timing.csv) = demi-période − derniers franchissements A et B − 3,2 ns de dispersion TI − 30 ps de réserve. Le calcul inclut par prudence toute la pente B. À 40 MHz avec 22 Ω il reste 6,52 ns au nominal et 3,28 ns au cas lent pour décalage capteur, gigue, établissement et maintien. Écarter les lignes en alerte électrique. TI caractérise 0,5 à 3,7 ns avec entrée de 0 à VCCI, excursion différente de celle étudiée. Mesurer aussi la pente d’entrée limitée à 5 ns/V et les deux demi-périodes réelles.

## Procédure pour CYCLOPE_GEN3_ESP32CAMSW

1. Maintenir OE inactif pendant la séquence H85. Contrôler la polarisation des onze entrées, y compris nappe absente. Les registres 0x3017 et 0x3018 à zéro après reset imposent de vérifier la direction des sorties avant activation. Si flottement, qualifier une polarisation ou écarter cette solution.
2. Sur banc, lire 0x302C après initialisation du mode. La [fiche OV3660, tableau 2-5 et registre PAD CONTROL](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) donne deux valeurs initiales différentes, 0x02 et 0x03. Conserver les six bits bas. Entre captures, tester successivement (ancien & 0x3F) | (indice << 6) pour indice 0 à 3, relire et restaurer la valeur initiale après essai. Les forces 1× à 4× n’ont aucune correspondance en ohms démontrée.
3. Quand les niveaux sont établis, autoriser OE puis capturer une mire à PCLK 12, 24 puis 40 MHz si disponible, XCLK 24 MHz. Mesurer aux deux extrémités, sur nappe courte et longue, aux limites de tension et température. Relever les onze voies par rapport à PCLK et compter les erreurs de trame. Retenir la plus faible force satisfaisant toutes les marges.
4. Inhiber avant arrêt vidéo et avant perte des rails. Injecter les pannes de chaque alimentation sur banc limité en courant et vérifier la protection indépendante du logiciel. Conserver les diagnostics de mode et de lecture SCCB.

## Coût et intégration

[Puissance dynamique indicative](puissance.csv) issue de Cpd A/B de 2/16 pF, données TI à alimentations égales extrapolées. À 24 MHz, cinq voies équivalentes et 15 pF, environ 41 mW. À 40 MHz et onze voies, supplément de 1,32 mA sur le cœur hors courant statique et appel capacitif. Requalifier DVDD, autonomie et thermique.

Le composant C20147, quatre 100 nF et le rappel représentent six poses supplémentaires et 86,99 mm². Avec onze 22 Ω, 17 poses et 106,22 mm², 1,52 à 2,69 USD hors montage. Sur la base H60 de 114 poses, cela donne 131 poses avant commande OE et éventuels rappels. Le gain de surface par rapport aux trois TXU0104 H65 reste conditionnel. Stock observé au relevé uniquement.

[Coupon KiCad 9](drc.csv) sans routage, quatre couches, passifs 0402. Gabarit TSSOP 48 de 4,4 × 9,7 mm au pas de 0,4 mm. Jeu 0,15 mm, zéro écart à cette règle et 46 à 0,20 mm. Confirmer le dessin DGV et les règles JLCPCB avant adoption. Aucun assouplissement du PCB produit. ERC, DRC et parité produit restent ceux du témoin H85.

## Reproduction

Sur copie, exécuter `python3 adaptation.py avc.ibs` avec sn74avc16t245.ibs extrait de SCEM451, puis `python3 drive.py`. Lancer chaque .cir avec LTspice. Exécuter `python3 courbes.py DOSSIER_RAW` puis la même commande suivie de `drive`. Régénérer le coupon avec `/usr/bin/python3 empreinte.py`. Contrôler les exports par `python3 controle.py`.

Le processus Wine du premier banc a renvoyé 143 après écriture du journal. Les deux journaux donnent une durée finale. Le lecteur a contrôlé les 231 et 55 nœuds jusqu’à 27 ns avec pas maximal de 10 ps. Les exports sont exploitables pour le tri, la qualification sur carte reste ouverte.
