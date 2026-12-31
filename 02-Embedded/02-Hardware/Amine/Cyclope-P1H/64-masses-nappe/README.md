# H64 · Nappe OV3660, masse commune et placement des alimentations

**Décision proposée.** Conserver 2,8 V pour DOVDD et AVDD. Garder la variante hybride H60 comme référence de comparaison et réserver la zone de J2 aux sorties de puissance caméra, au LDO du cœur, à leurs découplages et à TP14–TP17. Ne pas déplacer la consigne à 2,9 V pour compenser une chute résistive. Aucune suppression de protection, aucun ajout à la BOM, aucun routage produit.

[Critères](exigences.md) · [Bilan LTspice](bilan.csv) · [Mesures](mesures.csv) · [Protocole](banc.md) · [AMDEC](AMDEC.csv)

## 1. Pourquoi le retour change le résultat

Le [plan IADIY v0.9, page 3](https://www.iadiy.com/image/catalog/IADIY/products/camera-module/fpc-dvp-camera-module/DCM3M120M7/fpc-dvp-camera-sensor-module-DCM3M120M7.pdf) indique AGND en 2 et DGND en 15. Il ne précise ni leur couplage interne ni l’impédance des conducteurs. Les paires d’observation sont 11–15, 4–2 et 10–15. P1E raccorde les deux retours au même GND sur le PCB. Conserver un plan de masse continu. Ne pas relier de son propre chef des broches NC à la masse.

Avec des retours séparés dans la nappe et 16 mA sur IO plus 80 mA sur le cœur, DGND porte 96 mA. La chute IO est la somme de 16 mA × (R aller + R interrupteur) et de 96 mA × R retour. Pour 75 mΩ par conducteur et 175 mΩ d’interrupteur, elle vaut 11,2 mV. Une source basse à 2,716 V laisse **4,8 mV en continu**. À 147,106 mΩ par conducteur, elle ne suffit plus. Le budget 294,212 mΩ de H63 est ici réparti à parts égales entre aller et retour et non ajouté deux fois.

## 2. Banc de charge

Le [circuit LTspice](masseH64.cir) fait varier cinq facteurs. Le modèle est passif et les courants imposés. Les sources sont aux limites envisagées dans H48 et H62, soit 2,8 V ±3 % en IO et A et 1,5 V ±27,24 mV pour D. La dernière valeur inclut une sensibilité à la charge de 60 mV/A sur 79 mA. Le modèle suppose la régulation maintenue et deux interrupteurs de 175 mΩ. Il ne valide ni le démarrage ni le comportement des composants hors de leur domaine.

| Paramètre | Valeurs |
|---|---|
| r par conducteur, piste, contact et nappe compris | 40, 75, 147,106 ou 250 mΩ |
| mode 0 / 1 | AGND et DGND séparés par 1 MΩ ou couplés par 10 mΩ dans le module |
| mode 2 / 3 | Retours séparés avec DGND ou AGND dégradé à 1 Ω |
| profile 0 / 1 / 2 en mA IO, A, D | 6 / 28 / 64 puis 12,8 / 35 / 80 puis 16 / 35 / 80 |
| profil_paras 0 / 1 | 5 nH et 1 µF ou 25 nH et 100 nF, ESR 20 mΩ |
| high 0 / 1 | Sources basses ou hautes simultanément |

Un créneau de 6 µs part de 1 mA par rail et revient à ce niveau, fronts de 100 ns. Les valeurs de capacité représentent la capacité **effective côté capteur**. Les condensateurs de la carte placés avant la nappe n’y sont pas assimilables. Les défauts de 1 Ω ne représentent pas une ouverture totale. Le critère de tension seul ne détecte pas nécessairement un défaut de masse analogique, qui peut perturber le signal ou l’image.

La [solution indépendante](modele.py) utilise quatre courants de mailles et trois tensions de condensateurs. Chaque rampe affine est propagée par exponentielle matricielle. Les extrêmes sont échantillonnés tous les 5 ns. Comparer les treize mesures à LTspice pour chaque combinaison. Un accord entre moteurs confirme les équations du réseau choisi, sans valider les hypothèses du module.

**Résultats.** Les 192 cas LTspice sont terminés. Les 13 grandeurs comparées par cas diffèrent au maximum de 0,01607 mV entre les deux calculs. Sur 96 cas sans résistance de défaut imposée, 31 sortent de la plage IO dont 12 aussi de la plage cœur. Parmi ces 31 échecs, 24 correspondent au couple 25 nH et 100 nF. Les 96 essais avec contact dégradé donnent 47 cas hors plage. Sous défaut DGND, le cœur descend à 1,357 V. Sous défaut AGND, AVDD reste au-dessus de 2,666 V dans ce réseau et ne permet pas de détecter le défaut par simple seuil bas à 2,6 V. Ces décomptes décrivent la grille testée. Ils ne donnent aucune probabilité de défaillance en service.

## 3. Comparaison de solutions à charge identique

[Étude de sensibilité](sensibilite.csv) sur deux modes sans défaut, trois profils de courant et trois fronts de 50, 100 et 500 ns. Chaque ligne retient les extrêmes des 18 cas, à résistance, inductance et capacité données. Les colonnes de marge sont en mV. La superposition est permise ici parce que les sources sont fixes et le réseau linéaire.

| Variante | Combinaisons R, L, C dans la plage sur 32 | Limite |
|---|---:|---|
| H60 hybride | 10 | La marge IO est dominante |
| H63 avec LP5912 cœur | 10 | Le cœur perd 17,76 mV de marge par rapport à H60 |
| ALDO1 à 2,9 V | 28 | Dépassement possible des 3 V et marge d’entrée ALDO à vérifier |
| Source IO à 2,8 V ±1,5 % | 28 | Objectif de précision, sans régulateur qualifié ici. La chute d’entrée et le blocage inverse restent à démontrer |

À 75 mΩ, 25 nH et 100 nF, le cas à 2,9 V dépasse 3 V de 14,96 mV. À 1 µF, H60 reste dans la plage avec 2,64 mV seulement sur IO. Avec 40 mΩ et 1 µF, la réserve minimale atteint 4,03 mV à 25 nH. Ces points orientent les mesures fournisseur. Ils ne constituent pas une garantie sur l’intervalle entre les points et ne justifient aucune modification des composants du module.

## 4. Ce que la carte témoin apprend pour le routage

La [lecture KiCad de P1E](cuivre.csv) calcule les chemins de cuivre sur les trois réseaux sans zone, en traitant les pastilles comme équipotentielles. Le [DRC témoin](temoin.rpt) ne relève ni violation ni connexion ouverte. Ces résultats ne valent que pour P1E.

| Réseau | U1 vers J2 | Vias sur ce chemin | Condensateur vers J2 | Point de test vers J2 |
|---|---:|---:|---:|---:|
| VIO | 54,86 mm | 2 | C19, 25,58 mm | TP14, 23,58 mm |
| V28 | 54,26 mm | 2 | C17, 20,39 mm | TP15, 15,82 mm |
| V15 | 40,21 mm | 3 | C18, 4,36 mm | TP16, 5,77 mm |

Les chemins de 0,13 mm sont trop résistifs pour l’objectif proposé ci-dessous. Même en supposant partout 35 µm de cuivre à 70 °C, V15 représente environ 182 mΩ hors vias, soit 14,6 mV à 80 mA. Les trois condensateurs de 100 nF sont côté PCB. L’inductance de leur boucle dépend aussi du retour. Leur proximité géométrique ne garantit pas la qualité du découplage.

[Budget de placement proposé](pistes.csv) de 20 mΩ par aller sur carte et 10 mΩ par retour sur carte. Pour 0,4 mm de largeur et 35 µm de cuivre, limiter un aller à 13,57 mm avant déduction des étranglements et vias. À 18 µm, cette limite descend à 6,98 mm. Calcul par ρL/S, hypothèse de résistivité à 20 °C de 1,724 × 10⁻⁸ Ω·m et coefficient 0,00393/K. Les colonnes à 0,25 et 0,4 mm sont des comparaisons théoriques à longueur inchangée. Aucun élargissement automatique. Vérifier l’empilage JLCPCB réel, le cuivre fini, les échappements, le partage du plan, le courant et la température avant décision.

Garder le chemin condensateur–J2 sur la même face quand possible. Minimiser les vias de série et préserver les vias de retour nécessaires près des pastilles de masse. Ne pas faire traverser l’antenne ou le chemin de retour du DVP par les alimentations. Les objectifs de largeur ne doivent pas prendre le pas sur le dégagement de la nappe ou sur le maintien mécanique. Contrôler à nouveau après placement et extraction des parasites.

## 5. Reproduction

Utiliser Python avec pcbnew, NumPy et SciPy. Lancer LTspice en mode batch sur masseH64.cir puis exécuter `bash calcul.sh` depuis ce dossier. Le lecteur optionnel `python3 -B traces.py DOSSIER_RAW` vérifie la trace non compressée en plus du journal. Les données de simulation et les [essais synthétiques](essais.csv) du lecteur de mesures sont distincts. Aucune mesure sur matériel n’est disponible dans ce lot.
