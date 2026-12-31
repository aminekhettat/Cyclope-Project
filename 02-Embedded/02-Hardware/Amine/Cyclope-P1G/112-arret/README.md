# 112 · Arrêt et démarrage à froid

**Étude de routage, fabrication interdite.** Le [projet KiCad](KiCad/Quatre/Principal.kicad_pro) conserve les 164 empreintes du lot 111. La [BOM principale](../90-fronts/nomenclature-Marge.csv) reste inchangée. Les [quatre types de cartes](contraintes.txt) passent les deux contrôles de fabrication imposés.

## Continuité

Les lignes de commande MR_N, RUN_EN, INH, LED_CMD et PB sont désormais continues. Le [DRC](drc.rpt) recense 51 liaisons ouvertes contre 69, et 94 vias à reprendre contre 123. Aucun autre écart de géométrie ou de parité. [ERC](erc.rpt) vierge. La charge, le bus de télémétrie, la caméra et l’USB restent incomplets, voir le [relevé par réseau](reprise.csv).

Le [routeur](faces.cpp) peut changer de couche entre les deux faces et In2 en évitant les pastilles. Le premier ensemble de chemins provoquait sept coupures sur V33. La [sélection retenue](ajouts.txt) ajoute 159 segments et 20 vias traversants de 0,30 mm percés à 0,15 mm. Le [générateur](construire.py) retire cinq anciens vias, dont celui de C42. La masse In1 reste réservée. Le remplissage V33 utilise une isolation locale et une largeur minimale de 0,11 mm. Inspecter le [voisinage des pistes](proximite.csv) avant poursuite du routage USB. Sur In2, RUN_EN passe à 0,111 mm d’un via USB_DM. Ces distances planes excluent les zones et la superposition entre couches.

## Pourquoi le retour USB reste un risque

Le [banc de commande](commande112.cir) complète le modèle du [lot 90](../90-fronts/README.md) par les longueurs cumulées des pistes de chaque réseau, ramenées en série et chargées à 0,25 pF/mm. Cette approximation regroupe aussi les branches vers les points de mesure. Le faisceau conserve ses hypothèses antérieures. Les seuils de comparaison proviennent de la [fiche TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf).

Avec SYS déjà présent et une fuite USB vers EN de 10 kΩ, le pic EN atteint 0,194 V. Si SYS démarre 500 µs après le branchement, la fuite précharge EN. Il faut alors regarder le recouvrement entre SYS supérieur ou égal à 1,6 V et EN supérieur ou égal à 1,07 V. Ces deux minima donnent une enveloppe de risque.

Sur les [80 essais de démarrage tardif](froid112.csv), les quatre franchissements sur seize à 10 kΩ correspondent tous à la rampe SYS de 10 ns. Le [banc court](front112.csv) part de l’équilibre USB présent et SYS nul, sans compression des points. Il précise les maxima sur quatre combinaisons par ligne.

|Fuite|Durée à pas maximal 100 ps|Durée à 25 ps|Pic EN à 25 ps après SYS ≥ 1,6 V|
|---|---:|---:|---:|
|10 kΩ|6,09 ns|6,10 ns|1,72 V|
|1 kΩ|22,79 ns|22,79 ns|4,34 V|
|100 Ω|45,29 ns|45,34 ns|5,10 V|

Le modèle simplifié des transistors de niveau 1 génère des avertissements de géométrie. Il ignore les protections internes et la réponse réelle du convertisseur aux impulsions brèves. Aucun redémarrage réel ne peut être déduit du franchissement. Maintenir le risque ouvert. Mesurer simultanément SYS, EN et V33 aux broches sur émulateur limité en courant, avec et sans batterie. Vérifier également l’absence de redémarrage après arrêt et retrait du câble.

## Autres limites

- [STOP](stop112.csv) avec MR_N mesuré dans KiCad à 18,14 mm. À 50 Ω de sortie, 32 commandes réussies sur 32 sans défaut. À 200 Ω, 16 sur 32. La coupure du faisceau empêche l’arrêt.
- [BAT](bat112.csv) atteint 71,95 mV à 1,5 A. [V33](v33112.csv) atteint 48,16 mV à 600 mA contre 30,25 mV au lot 111. Rechercher un autre passage pour PB et INH afin de réduire cette pénalité. Voir les [résistances entre vias](plans.csv). Les retours et la régulation restent exclus.
- [BAT_SCL](bus112.csv) totalise 84,92 mm de pistes. Avec R109 de 2,2 kΩ et 40 à 400 pF de charge supplémentaire, 30 montées sur 60 dépassent 300 ns. Raccourcir ce trajet et vérifier la capacité avant d’envisager 400 kHz. BAT_SDA reste ouvert.
- Les [112 essais de cuivre ajouté](pistes112.csv) portent sur les [14 réseaux](longueurs.csv) à 5 mA. Maximum de 4,68 mV pour les pistes seules. Les vias et les couplages restent à caractériser.

## Reproduction

Exécuter `bash verifier.sh` avec KiCad 9, g++, Python, NumPy, Shapely et SciPy. Ce contrôle reproduit les défauts du jalon. Pour actualiser les 1 004 simulations, rejouer les huit fichiers .cir en mode batch sous LTspice puis `python3 bilan.py >bilan.txt`. Consulter le [bilan](bilan.txt) et les [200 essais de commande](commande112.csv).
