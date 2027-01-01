# H232 · Courant admissible et distribution de H227

**La marge au pire cas n’est pas démontrée.** Le [tableau de décision](Synthese.csv) couvre les 27 trajets, retours inclus, dans deux hypothèses de fabrication. H227 reste la seule carte étudiée. Aucun changement de piste ou de règle. Les 318 vias restent en place.

## Résultats utiles à la décision

| Situation | Résultat calculé | Conséquence |
|---|---|---|
| BAT, capture et émission, pack à 3,32 V et 140 mΩ, hypothèse J | 112,9 mA moyens, 202,8 mA efficaces, 782,9 mA durant 100 µs par 200 ms. Résistance aller à chaud 118,18 mΩ. Au pic, 92,53 mV aller et 4,86 mV retour avec les autres charges | Le passage interne de 0,24 mm dessiné devient 0,192 mm dans le test. À 14 µm, sa section de 4,17 mil² est hors de notre lecture de l’abaque. La boucle cuivre consomme 97,39 mV. |
| Même carte, charge active et port de 1 A supposé autorisé | USB5 et VBUS à 424 mA efficaces, 889 mA en pointe. Sur les passages de 8 et 7 mil², déficits respectifs de 112 et 136 mA au filtre +10 K. Pertes de 6,85 et 10,93 mW. La boucle totale de cuivre perd 89,59 mV à la pointe | Mesurer le gradient thermique de U2 à U1 et le courant du via VBUS proche de (116,05, 65,50) mm. Les classes de hausse de 10 à 20 K et 20 à 30 K supposent une piste uniforme isolée. Elles ne prédisent pas la température réelle. |
| Charge seule à 320 mA | Le port fournit 321,45 mA en continu. Le filtre le plus sévère parmi USB5, VBUS et le retour prise vaut 264 mA | [Seuils conditionnels](LimiteCharge.csv) à 3,70 V et 70 °C cuivre. Environ 262,6 mA en charge seule, 147,6 à 147,9 mA en activité. Ces bornes laissent zéro réserve. Aucune programmation proposée. Vérifier la puissance réellement dissipée et le courant de terminaison [H84](../84-vbus-axp/README.md). |
| Caméra pendant les 40 ms de capture à 3,70 V, 70 °C cuivre | Garde IO de −7,28 mV pour J et −4,22 mV pour P avec les charges agrégées de H156 | Avec J, 2,69772 V passent même sous 2,700 V. La charge auxiliaire de 18 mA de ce scénario diffère des commutations détaillées de [H229](../229-coincidence/README.md). Ne pas additionner leurs déficits. |
| LX1 et LX2, plateau H07 | 1,291 A efficaces sur 100 µs, maximum simulé de 2,015 A sur 760 µs d’observation. Chutes propres à chaud 4,94 et 5,01 mV | La durée exacte de la crête et sa répétition ne sont pas connues. En imposant la crête sur 100 µs et 8 mil², estimation adiabatique uniforme de 0,091 K à résistivité fixe. Les classes stationnaires LX des fichiers détaillés sont des contre-exemples de charge maintenue. Elles sont exclues de la synthèse. |

La charge fictive continue Camera_haute avec cellule résistive atteint 1,071 A sur BAT en J. Elle viole déjà plusieurs tensions. Il s’agit d’un essai de contrainte. Les conditions de service couvrent capture avec émission, charge active et charge seule à 3,70 et 3,32 V, cellule 140 mΩ et cuivre à 70 °C. Le verdict « réserve conditionnelle » concerne uniquement le filtre de section. Il ne valide ni une tension ni la carte.

## Section finie et incertitudes

Les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) et [PCBWay](https://www.pcbway.com/capabilities.html) sont détaillées en [H230](../230-fabricabilite/README.md). Le [guide JLCPCB](https://jlcpcb.com/blog/pcb-copper-weight) distingue la feuille de départ et le cuivre final. Les tolérances de feuille ne garantissent pas la métallisation. Les [structures PCBWay 23 à 25](https://www.pcbway.com/multi-layer-laminated-structure.html) donnent 17,5 µm de base externe puis 1 oz fini, avec 35 µm internes.

| Paramètre | J, candidat JLCPCB | P, sensibilité PCBWay |
|---|---|---|
| Épaisseurs nominales F/In1/In2/B, µm | 35 / 17,5 à 18 / 17,5 à 18 / 35 | 35 / 35 / 35 / 35 |
| Épaisseurs de test en µm, hypothèses internes | 30 / 14 / 14 / 30 | 30 / 30 / 30 / 30 |
| Largeur de test | 80 % du dessin, tolérance publiée ±20 % | 80 % du dessin sous réserve de contractualiser ±20 %. Le tableau distingue les pistes au-delà de 15 mil et les classes de précision |
| Métallisation | Moyenne publiée 18 µm | Plage générale 18 à 25 µm |
| Tube simulé, deux cas | 15 µm locaux, périmètre à 60 % et longueur à 110 % | Identique pour isoler l’effet du cuivre interne |

Ces hypothèses ne sont pas des minima garantis. Le facteur de périmètre simule un trou de 0,20 mm réduit à 0,12 mm. Il est appliqué uniformément par prudence, sans prétendre que la tolérance PTH composant s’applique aux vias. Les fournisseurs doivent préciser les minima locaux après gravure et dépôt, la section trapézoïdale, les outils et le diamètre fini. Les 34 jeux hors classe normale PCBWay et ses anneaux restent bloquants.

- [Sections par couche](Sections.csv), [segments](Segments.csv), [bornes](Bornes.csv) et [passages](Passages.csv). Le test de continuité érode le cuivre horizontal de chaque couche d’un rayon correspondant à la demi-largeur nécessaire pour une section donnée. Il cherche une liaison entre toutes les bornes par les trous communs, dans le cuivre avant perçage. Les paliers sont discrets. Un chemin large disponible ne prouve pas qu’il recevra tout le courant. Les [anneaux](../230-fabricabilite/Jeux.csv), les contacts et les tubes restent distincts.
- [Extraction](extraction.py) du cuivre rempli, 46 résolutions à partir du solveur H158. Le facteur 0,80 réduit la conductance des feuilles, plans et pastilles compris, sans modifier la géométrie. Il ne reproduit pas une disparition locale de cuivre. Les pads terminaux sont équipotentiels. Les contacts USB en parallèle sont supposés équilibrés. Les [94 contrôles](Controle.csv) recoupent la conservation du courant et de la puissance. Sur [72 résistances](Convergence.csv) à deux maillages, écart maximal 0,825 %. Les autres réseaux reposent sur la maille fine antérieure. Les fichiers Feuilles localisent les concentrations sensibles au maillage. Les pics ponctuels ne sont pas des densités garanties.
- [Tubes critiques](ViaCritique.csv) calculés avec le courant signé de chaque injection avant calcul efficace. Les [détails J](Vias-J.csv) et [P](Vias-P.csv) distinguent étage et ensemble. Le PCB peut conduire la totalité du courant sur un seul tube malgré plusieurs vias sur le même réseau. Ne pas supprimer de via sur le seul critère de résistance moyenne.

## Comment lire les essais

Les [profils H156](../156-distribution/scenarios.py) sont repris pour chaque coin. La séquence de 200 ms comporte 140 ms de repos, 40 ms de capture, 19,9 ms de radio puis 0,1 ms simultanée. Les profils soutenus répètent leur état sur 200 ms. Les [plateaux TI](Plateaux.csv) réutilisent les courants de [LTspice H156](../156-distribution/Conversion.csv) sur les nouvelles résistances. Ils ne constituent pas une nouvelle simulation du convertisseur. Les 858 mA agrégés du test H07 et les 2,18 A d’un autre essai de bobine ne sont pas le courant du pack. Le démarrage et le retrait USB restent à qualifier sur le procédé final. Les projections ne garantissent pas le profil usine AXP.

Les [courants J](Courants-J.csv) et [P](Courants-P.csv) comportent chacun 1 000 lignes. Les maxima de courant efficace, de crête et de chute peuvent venir de cas distincts, identifiés dans [Verdict J](Verdict-J.csv) et [Verdict P](Verdict-P.csv). Les tables [J](Retour-J.csv) et [P](Retour-P.csv) séparent l’aller et le retour simultanés. Le signe du retour peut s’inverser par impédance commune. Le courant de traduction revient par les masses des trois boîtiers et se soustrait au port de retour buck. Les [marges J](Marges-J.csv) et [P](Marges-P.csv) sont des différences en volts aux seuils du modèle. La nappe vaut ici 20 mΩ par branche avant correction thermique. La tension V33 basse supposée pour les marges est de 3,094 V, la puissance de conversion est budgétée à 3,3 V. Les sorties en perte de régulation sont indicatives.

Les pertes propres Ieff²R ne doivent pas être sommées sur un plan partagé. Utiliser les bilans quadratiques [J](Bilans-J.csv) et [P](Bilans-P.csv) intégrant les termes croisés. La colonne Rth10 donne 10 K divisés par la perte de ce seul réseau. Les autres sources de chaleur réduisent la marge disponible.

Le [graphique conservateur IPC-2152, p. 2](https://frontdoor.biz/HowToPCB/HowToPCB-extra/HowTo2152.pdf) est repris par interpolation des lectures H156, entre 5 et 100 mil², sans crédit de plan. La cible de +10 K est interne. Les petites sections hors domaine restent sans verdict thermique. Section10 est la première section de l’intervalle lu compatible avec le courant. Le calcul adiabatique sur 100 µs suppose 8 960 kg/m³, 385 J/kg/K, une section uniforme et la résistivité à 70 °C. Aucune classe d’échauffement ne remplace la mesure en coque ni le contrôle du contact peau et de la cellule.

## Reproduction

Sous jetable.py à priorité basse, utiliser `bash suite.sh`, `python3 cpu.py geometrie python3 geometrie.py`, `bash calcul.sh J`, `bash calcul.sh P`, puis `python3 cpu.py limites python3 limites.py` et `python3 cpu.py synthese python3 synthese.py`. Le lot réemploie les matrices existantes. Recalcul intégral dans une copie sans les CSV d’extraction. [Journal CPU](ChargeCPU.csv) avec première lecture interrompue sur port ldo absent, corrigée avec courant de repos nul et recalcul des deux procédés. [AMDEC](AMDEC.csv).
