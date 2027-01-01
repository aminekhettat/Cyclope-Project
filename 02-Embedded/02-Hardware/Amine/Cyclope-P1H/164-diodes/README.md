# H164 · Renfort des protections et budget caméra

La [copie Renfort](Renfort/Cyclope.kicad_pro) dérive de [H163 Direct](../163-usb/README.md). Cinq segments de masse passent de 0,18 à 0,25 mm et deux segments de D− de 0,13 à 0,20 mm vers D2. Voir les [coordonnées exactes](Sections.csv). Le schéma, la nomenclature, les fonctions et la position des 166 empreintes restent ceux de Direct. Par rapport à H161, D2 est décalée de +90 µm en X et −310 µm en Y. Par rapport à H155, R22 a également bougé de 15 µm.

## Résultat de conduction à 20 °C

Les résistances ci-dessous sont en mΩ. Les quatre contacts de masse du connecteur partagent également le courant de test. La mesure numérique se fait entre pastilles. Le contact mécanique de la fiche et les diodes ne sont pas inclus.

| Trajet | H161 | H163 | H164 |
|---|---:|---:|---:|
| A6 vers D1 | 77,685 | 25,673 | 25,673 |
| B6 vers D1 | 73,590 | 21,578 | 21,578 |
| A7 vers D2 | 6,749 | 7,086 | 5,113 |
| B7 vers D2 | 7,715 | 8,054 | 5,937 |
| D1 vers masse J1 | 3,786 | 3,789 | 3,788 |
| D2 vers masse J1 | 8,145 | 8,916 | 7,532 |

Les calculs sur [maillage fin](USB-164-0.07.csv) et [grossier](USB-164-0.10.csv) confirment que la pénalité de H163 sur les deux côtés de D2 est résorbée. L’écart sur la masse de D1 reste inférieur à l’incertitude de maillage. Une résistance plus faible en continu ne prouve pas une protection ESD suffisante. Le déplacement allonge le chemin physique de D2. Contrôler les inductances et la tension résiduelle avant de valider la solution.

## Carte et fabrication

- [318 vias](Vias.csv) contre 319 sur H155 et H161, gain de 0,313 %. Seul USB_DP passe de trois à deux. Les 68 GND et 28 V33 sont conservés. [H162](../162-vias/README.md) n’est pas cumulé.
- [Projection sur les plans](References.csv) identique à H163. Il reste 23,80 mm hors plan adjacent et hors voisinage des vias sur D+, contre 6,82 mm sur D−. Le contrôle porte sur les axes. Il reste à qualifier le couplage et la continuité du retour.
- [ERC](erc.json), parité et connexions manquantes à zéro. [DRC initial](reference.json) à 106 écarts dont 39 largeurs, 45 jeux et 22 retraits. Zéro pour les profils [expérimental](experimental.json), [0,1016](1016.json), [0,11](110.json) et [0,11 avec retrait 0,30](030.json). Les règles de référence restent actives.
- Quatre couches, 1 mm, même contour et mêmes accès J1, J2, J3. La [masse haute estimée](Masse.csv) reste à 55,56 g, dépassement de 5,56 g. La correction de masse modélise les feuilles de cuivre, hors effet du perçage supprimé. La vérification en volume et les essais de pose restent ouverts.

## Choix pour la poursuite

**Retenir H164 comme candidate de travail à 318 vias.** Garder H161 comme repli à 319 vias. Le compromis améliore les chemins continus de protection, le plan V33 et le retrait au bord par rapport à H155. Il reste à vérifier le retour haute fréquence et l’intégration mécanique locale. Aucune commande, mise sous tension ou publication.

Le [banc de D−](Moins.cir) complète le [banc de D+](../163-usb/Fronts.cir). Le contact est ramené à la bifurcation vers A7. Source de 1 V en 2 ns avec 35 Ω, tronc de 50 Ω, terminaison de 45 Ω, propagation supposée de 6,5 ps/mm. Les hypothèses de 30, 40 et 50 Ω concernent la seule branche de D2. À capacité identique parmi 1, 5 et 10 pF, [l’écart de franchissement](Moins.csv) reste inférieur à 4 ps face à H161 à 50 Ω. Il s’agit d’une sensibilité sur lignes idéales séparées, pas d’une validation de la paire USB ni d’un test de décharge.

Sur les [144 charges](Marges.csv), 21 passent contre 15 sur H155 et 21 sur H161. Les 106 écarts de référence concernent les mêmes objets que H161. Le [contre-calcul LTspice](Recoupement.csv) à chaud retrouve 2,70325 V sur IO, 2,69878 V sur AV, 1,47863 V au cœur et 3,08385 V au WROOM. Les pertes V33 baissent de 0,055 à 0,483 mW face à H161. Les pannes et l’inhibition restent à traiter selon [H160](../160-sections/Chronologie.md).

## Ce que peut résoudre le cuivre caméra

Le [calcul de limite](budget.py) teste 216 configurations avec deux valeurs de boucle de nappe à 25 °C. Chaque ligne retient le pire cas de 18 répartitions des charges auxiliaires et états du bus. À 70 °C la résistance admissible à 20 °C d’AL1 vaut sa résistance initiale plus la marge de tension signée divisée par le courant total du rail et par 1,1965. La marge utilise le minimum entre entrée module et logique locale, moins 2,705 V. Un plafond négatif exclut une correction par AL1 seule. Les autres rails, SYS et BAT doivent aussi convenir. Cette analyse de charge ne vérifie pas l’autorisation amont au démarrage.

| Boucle à 25 °C | Cas sur 216, AL1 actuelle | Section AL1 réduite de 20 % | AL1 interne 35 µm | AL1 idéale |
|---|---:|---:|---:|---:|
| 40 mΩ | 62 | 50 | 97 | 123 |
| 80 mΩ | 42 | 30 | 42 | 91 |

[Résultats détaillés](Budget.csv) et [ventilation par profil](Leviers.csv). Le test de section applique un facteur de résistance de 1,25 sur AL1 seule. Le [test à 35 µm](Hypothese35-0.02.csv) ramène AL1 de 128,61 à 82,74 mΩ sans recalcul des autres réseaux. Aucun empilage n’est changé. Il faudrait requalifier procédé, impédances et autres réseaux avant tout choix. **Aucun cas Pointe ne passe même avec AL1 idéale.** Ce profil de stress ne représente pas un courant maximal certifié.

À 3,70 V, cellule de 140 mΩ, sans USB ni émission et avec 18 mA auxiliaires, le profil Capture impose AL1 au plus à 28,31 mΩ pour une boucle de 40 mΩ. À 80 mΩ il échoue même avec AL1 nulle. Avec 6 mA auxiliaires et une boucle de 40 mΩ, la garde restante calculée est de 0,85 mV. Mesurer séparément la consommation locale des traducteurs et la boucle réelle, puis vérifier le pire cas au module. La réduction du courant auxiliaire est une hypothèse à vérifier. Les 40 mΩ ne sont pas un critère suffisant à eux seuls.

## Reproduction

Dans une copie sans résultats préexistants, sous jetable.py à priorité basse, exécuter `bash suite.sh`, `bash suite_electrique.sh`, `bash suite_camera.sh` puis `python3 cpu.py synthese python3 synthese.py`. Le [journal](ChargeCPU.csv) trace les mesures, attentes et reprises. Le premier contrôle de projection a rencontré une faute dans le nom de TemporaryDirectory, corrigée avant relecture. Les [risques](AMDEC.csv) restent ouverts.
