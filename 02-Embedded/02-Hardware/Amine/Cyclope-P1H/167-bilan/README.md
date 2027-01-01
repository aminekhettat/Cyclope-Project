# Cyclope Gen3 · Revue électrique H167

**Poursuivre les études sur le [cuivre H164](../164-diodes/Renfort/Cyclope.kicad_pro). Conserver la [copie H165](../165-adc/Mesure/Cyclope.kicad_pro) pour tester les deux ponts de mesure.** H166 et H167 sont des études. Elles ne désignent pas de nouveaux PCB. La fabrication, la mise sous tension et le port humain restent bloqués.

## Les fichiers à utiliser

| Besoin | Preuve |
|---|---|
| Référence et comparaison | [H155](../155-serigraphie/KiCad/Cyclope.kicad_pro), [H156 Angle](../156-distribution/Synthese.md), [H161 Bord](../161-bord/README.md) |
| Nomenclature | [H164 hérite de H154](../154-chgled/BOM.csv), [H165 change quatre valeurs](../165-adc/BOM.csv) |
| Validation du PCB | [H164](../164-diodes/README.md), [H165](../165-adc/README.md), [procédés et tolérances](../156-distribution/Procede.md) |
| Nappe et limites de charge | [432 cas](../164-diodes/Budget.csv), [effet de la section](../164-diodes/Leviers.csv), [relecture LTspice](../164-diodes/Recoupement.csv) |
| Séquencement et défauts | [Banc hôte](../157-camera/README.md), [injections H160](../160-sections/Chronologie.md), [retour hors tension H166](../166-retour-adc/README.md) |
| Arbitrage des risques | [Historique AMDEC](Registre.csv), [points ouverts H165](../165-adc/AMDEC.csv), [points ouverts H166](../166-retour-adc/AMDEC.csv) |

## Comparaison à charge identique

Les [27 trajets](Comparaison.csv) appliquent rigoureusement les mêmes courants H155 aux deux cartes. La résistance est en mΩ, les chutes en mV et les pertes en mW. Les largeurs, contours et perçages viennent du projet chargé dans KiCad. Onze des dix-sept réseaux ont une géométrie modifiée. Leur extraction est refaite au pas de H155 et avec les mêmes bornes. Pour les autres, la [différence symétrique](Surfaces.csv) est nulle sur chaque couche et les perçages sont identiques. La comparaison emploie les résultats précédents de ces six réseaux.

| Trajet, résistance à 20 °C | H155 | H164 |
|---|---:|---:|
| J3.1 vers U1.33 | 66,872 | 62,277 |
| Aller batterie avec retour cuivre | 79,160 | 74,565 |
| V33 vers WROOM | 51,754 | 50,354 |
| AL1 vers U151 | 160,907 | 128,513 |
| DOVDD vers J2.14 | 73,245 | 51,400 |
| Cœur vers J2.15 | 162,245 | 157,066 |

La valeur historique de 73 mΩ ne correspond pas au seul aller de la carte de départ. Sur H164, la batterie à 70 °C perd 57,70 mV à l’aller sous la crête imposée de 774 mA, contre 61,96 mV sur H155. Le courant efficace imposé de 202 mA donne 3,03 mW contre 3,26 mW. Ajouter séparément les résistances de protection, cellule, contacts et faisceau si elles ne sont pas déjà dans le banc. Les 858 mA agrégés et les pointes d’inductance ne sont pas des courants batterie.

Les ports partagés ne s’additionnent pas. Pour les charges simultanées, utiliser les [matrices couplées](../164-diodes/Convergence.csv). Des valeurs différentes peuvent résulter du pas et des pastilles rendues équipotentielles. Ainsi AL1 à 0,02 mm donne 128,612 mΩ et DOVDD avec les ports auxiliaires donne 50,365 mΩ. Les deux hausses isolées sur les retours GND pack et IO, inférieures à 0,003 %, ne sont pas résolues par le maillage.

### Décision de routage

La monocarte reste à quatre couches, 1 mm, 166 implantations et [318 vias](Vias.csv) contre 319. H162 est écartée pour le retour de CLR2_N. H163 est remplacée par H164 pour le retour de D2. À ce stade, zéro connexion manquante, zéro ERC, zéro divergence de parité et zéro DRC expérimental, y compris au profil 0,11 mm avec retrait 0,30 mm. Les [106 écarts de référence](../164-diodes/reference.json) restent ouverts contre 108 sur H155. Aucun changement de règle pour les masquer. Les nouveaux rapports de pont ne changent pas le cuivre. La [BOM](../165-adc/BOM.csv) reste à 135 CMS sous 50 codes, hors DNP et points de test. L’objectif historique de 84 pièces sous 34 codes reste dépassé.

## Conditions avant toute suite matérielle

1. **Surveillance caméra.** Les entrées ADC amont peuvent accepter un interrupteur ouvert. Une mesure sur les TP14, TP15 et TP16 ne renseigne pas sur les chutes de la nappe. Confirmer chaque tension différentielle au module avant le rail suivant, puis surveiller pendant la vidéo et l’arrêt. L’arbitrage sur la surveillance aval embarquée est requis avant de changer l’architecture. La copie H165 ne l’implémente pas.
2. **Courant et séquence.** La simulation chaude à boucle de 80 mΩ donne 2,70325 V en IO, sous la cible exploratoire de 2,705 V. Même avec AL1 idéale, aucun cas de stress Pointe ne passe. Mesurer les courants de chaque traducteur et la boucle de la nappe, borner la dispersion des régulateurs et confirmer les charges synchrones. Ne pas autoriser un démarrage sur le seul calendrier.
3. **Reset et alimentation.** Obtenir le profil usine AXP2101 et les limites de la cellule. Vérifier les polarités, le démarrage sans firmware, les défauts de bouton, la charge seule, la reprise et le retrait USB. Qualifier les retours vers les GPIO hors tension, l’inrush, la coupure de surtension, les droits de courant et les essais ESD. Les deux ponts à 24,9 / 10 kΩ améliorent le comportement au reset sans garantir l’isolation.
4. **Températures et mécanique.** Le [criblage](Thermique.csv) reprend l’approximation [IPC-2152 de H156](../156-distribution/README.md), appliquée à la plus petite section. Les deux LX dépassent la limite indicative de hausse de 10 °C sur le plateau à 0,739 A efficaces. USB5 est à la résolution de lecture du graphique. Ces alertes ne donnent pas la température locale. Vérifier la stabilité dynamique du TPS63802 et les boucles de commutation au banc. Le [modèle de boîtier H156](../156-distribution/Boitier.csv) en capture TX à 35 °C, coin Bas avec lame de 0,35 mm, donne un point à 40,12 °C et une cellule à 40,39 °C. Ces estimations restent à reprendre sur l’assemblage réel. La [masse H164](../164-diodes/Masse.csv) atteint 55,56 g au pire cas, soit 5,56 g de trop. Aucune modification de coque ou de pince.
5. **AMDEC et validation.** Le [registre](Registre.csv) conserve les 81 lignes de H156 et les observations ultérieures. Ses 124 entrées distinctes après retrait des répétitions textuelles sont des constats historiques, plusieurs pouvant décrire le même risque. F18 est l’identifiant hérité du contrôle des points de test. Les observations de variantes écartées restent traçables. Aucune clôture de sécurité sur seule simulation.

## Reproduire le bilan

Sous jetable.py à priorité basse, depuis ce répertoire, exécuter `python3 cpu.py geometrie python3 geometrie.py`, `bash suite.sh`, `python3 cpu.py comparaison python3 comparer.py`, puis `python3 cpu.py registre python3 registre.py`. Le lot réutilise les extractions présentes. Utiliser une copie dépourvue des onze CSV de réseau pour les recalculer. La [surveillance](ChargeCPU.csv) porte sur les calculs locaux. Le contrôle des journaux H157 à H167 vérifie les cinq secondes et la marge de chaque admission et reprise. Les pics globaux restent possibles en cours de tâche.
