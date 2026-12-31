# H04 · Caméra sur carte unique

**Décision en revue.** Conserver l’OV3660 comme cible. Suspendre l’alimentation et le placement de J2. Le plan du module, les niveaux garantis et la maquette d’intégration demandent encore une vérification commune. Les résultats portent sur le témoin P1E et des modèles d’étude. Aucun changement de schéma ni de routage.

[Contacts](contacts.csv) · [Mesures](bilan.txt) · [Catalogue](catalogue.csv) · [AMDEC](AMDEC.csv)

## F3 · Suivre la nappe jusqu’au processeur

Le [plan IADIY v0.9 p. 3](https://www.iadiy.com/image/catalog/IADIY/products/camera-module/fpc-dvp-camera-module/DCM3M120M7/fpc-dvp-camera-sensor-module-DCM3M120M7.pdf) indique AVDD 2,8 V en 4, DVDD 1,5 V en 10 et DOVDD 2,8 V en 11. Le résumé p. 2 cite aussi 1,8 V et juxtapose 1280 × 800 et 2048 × 1536. La vue arrière montre 01 à droite, 24 à gauche. Faire confirmer le modèle exact, la face conductrice par rapport à la lentille, l’enfoncement, la liaison du régulateur interne, les niveaux garantis et l’ordre de coupure. Aucune inversion déduite d’un seul dessin.

Le contrôle pcbnew lit les 24 contacts de P1E. Il retrouve les trois alimentations ALDO2, ALDO3, ALDO1 respectivement, les deux masses, trois NC et seize signaux. Les ponts R32 et R33 isolent XCLK et RESET pour les essais. Les GPIO du [profil de travail](../../Cyclope-P1G/12-interface/affectation.csv) concordent avec les pastilles. Le logiciel historique doit encore être adapté. Identifier sur sérigraphie la broche 1, la face de contact et le sens d’insertion. Vérifier la continuité sur gabarit avant application d’une tension.

## Allocation 3D · Défaut d’alignement

Dans [Integration](../01-faisabilite/Integration.csv), la rangée de contacts est centrée à Z = 0. La rangée KiCad va de −8,25 à +3,25 mm, centrée à −2,50 mm. Les axes diffèrent de cinq pas. Les limites B.Fab en X sont 8,5 et 15,5 mm contre 11,5 et 16,5 pour le volume simplifié. La surface de contact interne de J2 reste à localiser sur le plan fabricant.

Recentrer J2 seul porterait son ancrage supérieur à Z = 8,55 mm pour un bord à 7 mm. Le dépassement atteint 1,55 mm. Une réserve d’étude de 0,30 mm porterait le déplacement requis du bord à 1,85 mm. Déplacer en bloc le PCB et l’antenne de cette valeur consommerait plus que le jeu de 0,25 mm. Comparer un connecteur plus étroit, le repositionnement relatif de la carte et du module radio et un autre chemin de nappe dans le même boîtier. Interdire toute torsion imposée par le verrou.

La longueur disponible nominale sous le support vaut 21 − 8 = 13 mm. Le trajet modélisé consomme déjà 13 mm, dont π mm pour le quart de cercle de rayon 2, puis 5,358 mm droits et 4,5 mm de languette. Les tolérances ±0,10 mm de chaque cote peuvent enlever 0,20 mm en cumul extrême. Aucun mou démontré. Garder la reprise d’effort sur le berceau, hors verre et pli. Exiger rayon admissible du fournisseur, verrou ouvert puis fermé, effort de traction et contrôle après vibrations.

## F3 et F5 · Trois alimentations sous surveillance

La [fiche OV3660](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) §2.4 et tableau 8-3 recommande le cœur externe à 2,8 V d’interface et préfère le cœur interne à 1,8 V. Les deux bancs d’alimentation supposent le cœur externe. Interdire la source 1,5 V si le module emploie son régulateur interne.

- [42 balayages continus](railsH04.csv). Charges typiques analogique 28 mA, cœur 64 mA, E/S 4 ou 6 mA. Résistance hypothétique 0,25 Ω par voie, chute de régulateur balayée de 50 à 250 mV. La fiche [AXP2101](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf) donne ±3 % à 10 mA et une chute de 200 mV à 3,3 V. Leur extrapolation sert à tester la sensibilité. Dans 12 cas sur 42, AVDD descend sous 2,6 V. À VSYS = 2,8 V et 200 mV de chute, il reste 2,593 V. À 2,9 V et 250 mV, il reste 2,643 V. Déterminer le seuil de délestage par mesure avec ondulation et hystérésis, avant de fixer un seuil batterie.
- Les trois LDO dissipent jusqu’à 246 mW dans le modèle à VSYS = 4,4 V. À 3,7 V, deux heures continues demandent 192 ou 196 mAh au rail système pour ces charges seules. Le budget exclut radio, logique, conversion, vieillissement et réserve. Mesurer simultanément peau, PMIC et cellule en charge et en acquisition.
- [162 transitoires](delaisH04.csv). Trois réponses indépendantes du premier ordre avec constantes de 50, 300 ou 1000 µs. Stabilité définie ici à 98 %. Avec des commandes espacées de 1, 3 ou 6 ms, respectivement 15, 21 ou 27 combinaisons sur 27 respectent l’ordre DOVDD, AVDD, DVDD. Attendre 5 ms après la commande de DVDD donne au pire 1,088 ms après stabilisation. Même 9 ms ne laisse que 88 µs de marge au pire. Utiliser une preuve de stabilité ou un délai garanti sur limites vérifiées.
- Maintenir PWDN haut, RESETB bas et les sorties isolées au démarrage, y compris au profil usine. Attendre au moins 5 ms après stabilité du cœur avant de relâcher PWDN. Garantir XVCLK depuis au moins 2 ms et attendre au moins 20 ms après la dernière libération de PWDN ou RESETB avant le premier accès. Sur défaut, inhiber matériellement les signaux et l’alimentation, rejeter l’image et exiger un nouvel appui valide.
- [120 décharges](fuiteH04.csv). Le registre 0x10 bit 5 de l’AXP active la décharge au POR. Son impédance effective reste à mesurer. Sous injection globale hypothétique de 1 à 100 µA et capacité 1 à 6 µF, une décharge commutée équivalente à 220 Ω atteint moins de 100 mV à 10 ms dans 24 cas sur 24 contre 8 avec 1 kΩ. Ce seuil vient de l’isolation AXC. Il ne garantit pas la sécurité du capteur. Le courant imposé explore une panne, sans assimiler Ioff à un courant injecté dans le rail. Le modèle sans écrêtage perd son sens physique au-delà des rails. Aucun ajout de résistance permanente. Mesurer les trois rails et chaque ligne avec caméra éteinte, MCU actif, en reset et éteint.

## F3 et F4 · Coût et surface de la translation

À DOVDD = 1,8 V, VOH minimal publié 1,62 V contre 2,475 V exigés par l’ESP à 3,3 V. Le direct présente un déficit de 855 mV. À 2,8 V, ne pas extrapoler les niveaux de la fiche du capteur. En outre, les tables VIH/VIL [AXC](https://www.ti.com/lit/ds/symlink/sn74axc8t245.pdf) ne couvrent pas explicitement l’intervalle ouvert 2,7–3,0 V. Les variantes AXC ci-dessous ne sont candidates qu’à 1,8 V ou après garantie écrite. Vérifier également l’isolation des commandes 3,3 V vers le capteur.

|Option pour les 14 lignes hors SCCB|Surface nominale des deux boîtiers|USD la paire selon JLCPCB|Limite|
|---|---:|---:|---|
|2 × AXC RJW|16 mm²|20,64–26,26|36 unités relevées, forte contrainte de coût|
|2 × AXC PW|99,84 mm²|1,06–2,12|Environ 12,5 % d’une face de 798 mm² avant dégagements|
|[AVC RHL](https://www.ti.com/lit/ds/symlink/sn74avc8t245.pdf) pour D0–D7 et AXC RJW pour les six autres|27,25 mm²|10,88–14,16|Deux références et délais différents entre PCLK et données|
|2 × [AXCH RHL](https://www.ti.com/lit/ds/symlink/sn74axch8t245.pdf)|38,5 mm²|2,53–3,68|Maintien de bus actif incompatible avec une hypothèse simple de rappels imposés. Écarter en première intention|

Avec AXC, regrouper huit données dans un sens, puis trois synchronisations dans un sens et trois commandes dans l’autre grâce aux deux groupes de quatre. Neutraliser les entrées inutilisées. Rappeler OE inactif côté permanent avant toute commutation. À une alimentation nulle et l’autre à 3,6 V, prévoir jusqu’à 25 µA côté alimenté par AXC dans la colonne la plus défavorable, hors courants de broche. Pour AVC, 15 µA dans cette condition. Un AVC seul par groupe de huit ne fournit pas deux directions indépendantes. Ne pas créditer une autonomie sans le coût dynamique des fronts.

**Sous-total exploratoire à périmètre P1E constant.** En conservant les 84 pièces codées, compter deux traducteurs AXC identiques, un TCA9406DCTR dédié au SCCB, six 100 nF C1525, deux rappels supplémentaires C25879 côté SCCB, deux pour RESETB/PWDN et un rappel commun OE C190095. Soit +14 pièces et +2 références, 36 références pour 98 pièces dans cette hypothèse caméra seule. R24/R25 restent à dimensionner. Les deux 0 Ω R32/R33 et J2 sont déjà comptés. Ne pas additionner mécaniquement les références communes avec H02. Le TCA, les résistances, les rails par défaut, le séquencement autonome, les temps de propagation et la protection des GPIO restent à qualifier. Les prix excluent assemblage, stock réservé et transport. Aucun approvisionnement lancé.

Reproduire les trois fichiers .cir avec LTspice 26.2.1 en mode batch puis exécuter `python3 -B controle.py > bilan.txt` sous KiCad 9 avec pcbnew. Pour une nouvelle cotation, passer un répertoire de cache vide à `python3 catalogue.py`. La comparaison exploite le plan v0.9 dont le SHA-256 est `2760a3a8cff8c8a04ae6773e73abf8d36044238e511e2a82e46cc88b0f6faacc`. Les contrôles ERC, DRC et parité du [témoin](../01-faisabilite/README.md) ne valident aucune proposition nouvelle.
