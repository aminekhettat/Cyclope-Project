# H104 · Un circuit octuple peut-il remplacer deux TXU0104 ?

**Décision.** Écarter le SN74LXC8T245RHLR pour la première maquette. L’option économise deux poses mais augmente la surface réservée de 10,72 mm², ajoute un code distinct et augmente le coût aux deux bornes du relevé. Conserver le banc H103 avec trois TXU0104 et porte XCLK distincte. Aucune modification du schéma produit.

[Schéma de comparaison](DVP.pdf) · [Nomenclature du banc](nomenclature.csv) · [Bilan temporel](bilan.csv) · [Budget](budget.csv) · [Risques](AMDEC.csv)

## 1. Comparaison au même périmètre

| Variante avec porte XCLK | Poses du bloc | Surface réservée | Composants USD | Carte projetée, poses / codes |
|---|---:|---:|---:|---:|
|Directe|3|13,36 mm²|0,018 à 0,037|114 / 47|
|Trois TXU0104|13|50,38 mm²|0,950 à 1,913|124 / 48|
|LXC8T245 et TXU0104|11|61,10 mm²|1,463 à 2,086|122 / 49|

Le [relevé JLCPCB](catalogue.csv) identifie [C2925682](https://jlcpcb.com/partdetail/C2925682) et [C5187176](https://jlcpcb.com/partdetail/C5187176). Le prix des composants exclut montage et inspection. Les sommes de rectangles KiCad ne garantissent pas le placement ni le routage. La comparaison H60/H95 inclut la porte XCLK, son 100 nF et R32 de 22 Ω dans les trois lignes. Ces trois poses communes sont externes au banc. La recherche JLCPCB du boîtier RJW de la famille LXC ne donne pas de référence confirmée. Le RJW de la famille AXC ne prouve aucune équivalence des entrées.

## 2. Brochage et arrêt

La [fiche TI SN74LXC8T245, tableau 5-1, §6 et §8](https://www.ti.com/lit/ds/symlink/sn74lxc8t245.pdf) distingue RHL et RJW. Sur RHL, DOVDD commuté alimente VCCA en 1 et DIR en 2. Les données D0 à D7 entrent de 3 à 10 et ressortent de 21 à 14. V33 alimente 23 et 24. Trois découplages de 100 nF desservent les broches d’alimentation du LXC. U293 porte HREF, VSYNC et PCLK. Son entrée libre est reliée à la masse.

Le banc réutilise PWDN en 22 pour inhiber l’octet quand PWDN est haut. Le rappel commuté de 1,5 kΩ est externe. Une fuite de commande de 2 µA représente 3 mV de chute sur ce rappel. Avec un retour de PWDN au niveau bas en défaut, le LXC peut encore conduire même si RUN inhibe U293. L’extinction simultanée des onze voies est donc à démontrer. Pour un rail nul, la borne Ioff de 2,5 µA par E/S donne 20 µA sur huit broches dans le scénario de somme des maxima. Cette valeur ne fixe ni le courant total de veille ni le comportement pendant les rampes. Les rappels dynamiques sont temporaires. Vérifier les entrées flottantes, les sources absentes et la perte de masse.

Le courant combiné hors charge du LXC est borné à 12 µA dans les conditions de la fiche sur la plage étendue. La capacité de données publiée à 3,3 V atteint 10 pF. Avec 1,5 pF de raccord, l’hypothèse de 11,5 pF par donnée ajoute 6 pF par rapport au banc H103. Pour huit données alternant toutes à PCLK 10 MHz, la charge externe supplémentaire représente environ 1,88 mW à 2,8 V selon 8 × 6 pF × V² × PCLK / 2. Les consommations internes et les rendements restent à mesurer avant de chiffrer l’autonomie.

## 3. Sensibilité et contrôles

[LTspice 26.2.1](octetH104.log) rejoue dix réseaux à 2,70 V locaux et 90 % de niveau haut, PCLK 24 MHz et rampe de 4 ns. Les huit données portent 11,5 pF et les trois signaux de synchronisation 5,5 pF. La comparaison de [120 formes](ecarts.csv) au calcul par matrices de lignes donne un écart inférieur à 1,88 mV. Les valeurs sont des hypothèses de charge, sans modèle IBIS qualifié.

Le [balayage](cas.csv) reprend H103. Le LXC présente les mêmes repères de seuils de données à 2,3 et 3 V. Avec les délais des tables voisines à 2,5 V ±0,2 V côté A et 3,3 V ±0,3 V côté B, les données prennent 3 à 11 ns et l’horloge 0,5 à 12 ns. La dispersion maximale retenue est 10,5 ns avant les 3,7252 ns du modèle de sortie H95. Ces hypothèses ne garantissent pas le délai à 2,8 V ni la charge du boîtier RHL.

- Sur 960 cas par variante, le montage mixte atteint 954 captures et 902 contrôles continus contre 956 et 904 en H103. Les six échecs de capture sont à 24 MHz.
- À 10 MHz les deux chemins donnent 480 captures sur 480. Le minimum de temps restant du montage mixte est 28,72 ns. Cela ne garantit pas les excursions électriques. À 4 ns de rampe, le minimum brut atteint encore −0,479 V dans le modèle sans écrêtage.

## 4. KiCad et reproduction

Le schéma de banc est à lire avec la [table des broches](nomenclature.csv). ERC sans message. La projection temporaire monocarte à quatre couches contient deux circuits et six passifs 0402. Aucune violation géométrique ni erreur de parité aux jeux de 0,15 et 0,20 mm. Les [21 connexions ouvertes](drc.rpt) correspondent au placement sans pistes. L’empreinte RHL0024A de travail reprend les 24 pastilles périphériques du plan TI, page 31 du PDF consulté. Le cuivre central 25 est simplifié sans extensions ni pochoir. Ne pas fabriquer cette empreinte.

Exécuter generer.py puis octetH104.cir sous LTspice au format RAW binaire standard. Avec NumPy, lancer recouper.py DOSSIER_RAW puis variante.py et controle.py. Pour régénérer le banc avec KiCad 9 et pcbnew, exécuter kicad.py puis budget.py. Le catalogue est archivé pour reproduire le calcul de coût.
