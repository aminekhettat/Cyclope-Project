# H160 · Réduction de la chute du rail caméra AL1

[Séquence et défauts · 12 transitoires et 96 contrôles ponctuels H157](Chronologie.md)

**Retenir la [copie Renfort](Renfort/Cyclope.kicad_pro) pour les études électriques.** La baisse de résistance est reproductible sans substitution ni déplacement d’empreinte. La marge de capture reste insuffisante pour généraliser le choix de nappe. L’architecture et le marquage H156 sont inchangés. Identifier la copie par son dossier. Fabrication et mise sous tension restent bloquées.

## Ce qui a changé

Le [calcul de dégagement](sections.py) échantillonne les axes existants par pas de 0,10 mm au plus. Sur AL1 entre U1.18 et U151.1, [l’algorithme](renforcer.py) maximise par segment la diminution de longueur divisée par la largeur, approximation de la résistance à épaisseur constante. Il autorise un tronçon renforcé par segment, de 0,40 mm de long au moins et de 0,60 mm de large au plus. La validation utilise le cuivre réel.

[Neuf renforcements](Segments.csv) sur les deux faces et In2 ajoutent neuf raccords de piste. Le [contrôle](audit.py) vérifie que chaque raccord rejoint le segment d’origine sans réduction de largeur. Le premier contrôle par aire seule a signalé de très petits écarts de polygonisation, jusqu’à 0,000039 mm². La vérification finale compare directement les extrémités, largeurs et couches, puis contrôle la couverture à la résolution de simplification du solveur de 0,6 µm. Les autres réseaux de puissance, dont GND et V33, sont comparés sans cette approximation supplémentaire.

| Critère | H155 | H159 | H160 |
|---|---:|---:|---:|
| AL1 à 20 °C, maillage 0,02 mm | [161,00 mΩ](155-AL1.csv) | [145,55 mΩ](159-AL1.csv) | [128,71 mΩ](AL1-0.02.csv) |
| Chute à 70 °C et 100 mA | 19,26 mV | 17,41 mV | 15,40 mV |
| Perte à 70 °C et 13,95 mA efficaces | 37,51 µW | 33,91 µW | 29,99 µW |
| Configurations favorables à 40 mΩ avec garde IO | non rejoué | 50/216 | 62/216 |
| Configurations favorables à 80 mΩ avec garde IO | non rejoué | 42/216 | 42/216 |
| Vias et implantations | 319 et 166 | 319 et 166 | 319 et 166 |
| DRC de référence | 108 | 106 | [106](reference.json) |

La résistance baisse de 20,1 % depuis H155 et de 11,6 % depuis H159. Les pas de [80 µm](AL1-0.08.csv), [40 µm](AL1-0.04.csv) et [20 µm](AL1-0.02.csv) donnent 128,41, 128,61 et 128,71 mΩ. In2 représente encore 94,54 mΩ. Les [72 bilans](Pertes.csv) à charges identiques reprennent le criblage thermique de [H156](../156-distribution/thermique.py). À 70 °C et section réduite de 20 %, le profil Capture_TX donne 19,25 mV à 100 mA. La classe de hausse locale estimée reste inférieure ou égale à 10 °C à courant efficace dans ce cas. Cela ne qualifie ni les environs de l’AXP, ni le contact peau ou cellule dans le boîtier.

## Effet sur la caméra

[LTspice](R160.txt) et [comparaison statique](Recoupement.csv) sur le banc de H159. Seul AL1 change dans le [circuit](R160.cir). Le cas Fiche à chaud avec boucle de 80 mΩ à 25 °C donne 2,70325 V au minimum sur l’IO de 14 à 15 ms, au lieu de 2,70276 V. Il manque 1,75 mV pour les 5 mV de garde exploratoires. Le cœur utilise le modèle TI, les sorties AXP et les commutateurs restent conditionnels. La chronologie, les défauts de coupure et la nécessité de confirmer les trois sorties aval restent ceux de [H157](../157-camera/README.md).

Sur [144 cas statiques](Marges.csv), 21 passent les seuils simples contre 18 pour H159 et 15 pour H155. En Capture à 3,32 V à vide, cellule 140 mΩ, boucle 80 mΩ, sans TX et avec 18 mA auxiliaires, IO reste à 2,69916 V et SYS à 3,19178 V. Les deux seuils sont manqués. Les 144 cas et les [216 configurations avec garde](Domaine.csv) ont des hypothèses différentes. Aucun verdict favorable de H159 ne se dégrade dans les deux séries.

| Limite de boucle J2 et nappe à 25 °C, Capture sans TX, cellule 3,70 V et 140 mΩ | H159 | H160 |
|---|---:|---:|
| Batterie et 6 mA auxiliaires | 47,5 mΩ | 53,6 mΩ |
| USB 500 mA et 6 mA | 37,7 mΩ | 43,8 mΩ |
| Batterie et 10 mA | 21,9 mΩ | 29,2 mΩ |
| USB 500 mA et 10 mA | 12,0 mΩ | 19,4 mΩ |
| 18 mA dans les deux situations | échec à 0 mΩ | échec à 0 mΩ |

Une boucle de 40 mΩ ne suffit donc que sous conditions de charge. Le courant de 6 mA inclut les rappels. Mesurer la consommation des traducteurs et des rappels en simultané, la résistance de chaque contact et conducteur, puis les tensions distantes pendant la séquence. Aucun seuil logiciel n’est dérivé de la seule tension à vide. [AMDEC complémentaire](AMDEC.csv).

## Vérifications et reproduction

- [ERC](erc.json), connexions restantes et parité à zéro. Les 39 largeurs, 45 jeux et 22 retraits du profil initial concernent les mêmes objets que H159. Zéro écart aux profils [expérimental](experimental.json), [0,1016](1016.json) et [0,11 mm](110.json). Le retrait de 0,25 mm reste inférieur à l’objectif de 0,30 mm.
- [Vias par réseau](Vias.csv) inchangés, gain nul. Le contrôle porte sur les dimensions et le nombre de perçages, les 166 implantations, le contour, les quatre couches et l’épaisseur de 1 mm. Les [surfaces de cuivre](Cuivre.csv) donnent environ 0,92 mg supplémentaires depuis H159 avec les [hypothèses de H156](../156-distribution/Procede.md). La [masse haute](Masse.csv) atteint 55,559 g. La limite de 50 g reste dépassée. Les accès mécaniques n’ont pas été requalifiés en 3D.
- Sur copie de travail, utiliser sous jetable.py à priorité basse et dans l’ordre `bash suite.sh`, `bash extraction.sh`, `bash simulation.sh`, `bash comparer.sh`, puis `python3 cpu.py masse python3 masse.py`. Le [journal CPU](ChargeCPU.csv) conserve les admissions et le suivi. L’extraction et les essais de référence travaillent sur copies temporaires. Le banc LTspice vérifie les empreintes des modèles et du circuit avant de réutiliser un résultat.
