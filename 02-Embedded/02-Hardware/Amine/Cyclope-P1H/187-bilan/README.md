# Cyclope Gen3 · Bilan électrique H187

**La conception reste en étude.** La copie [H182 Couloir](../182-couloir/Couloir/Cyclope.kicad_pro) donne la plus faible résistance AL1 des copies routées contrôlées ici. Garder [H164 Renfort](../164-diodes/Renfort/Cyclope.kicad_pro) comme référence et [H165 Mesure](../165-adc/README.md) comme proposition d’instrumentation. Ne pas transférer ces modifications vers les originaux. Ni les marges caméra, ni la séquence de sécurité, ni la masse ne sont qualifiées.

## Résultat à périmètre constant

Le [tableau des 27 trajets](Comparaison.csv) reprend les courants de [H167](../167-bilan/README.md), résistances à 20 et 70 °C, pertes efficaces et chutes de crête. Les longueurs électriques sont modélisées à partir du cuivre rempli. Les valeurs des réseaux inchangés sont reportées depuis H164. Les [surfaces H179](../179-diagonale/Surfaces.csv) et [H182](../182-couloir/Surfaces.csv) identifient les réseaux à réextraire. Les résistances partielles ne s’ajoutent pas indistinctement lorsque les courants partagent des tronçons.

| Trajet à 20 °C | H155 | H164 | H179 | H182 |
|---|---:|---:|---:|---:|
| AL1 en mΩ, maille de 40 µm | 160,907 | 128,513 | 125,121 | 114,109 |
| V33 vers WROOM en mΩ, maille de 110 µm | 51,754 | 50,354 | 50,354 | 50,588 |
| Vias | 319 | 318 | 318 | 318 |
| Écarts DRC de référence | 108 | 106 | 106 | 106 |

AL1 gagne 29,08 % face à H155. Le trajet V33 du WROOM perd 0,46 % face à H164, à comparer à la résolution de l’extraction. Le recul estimé atteint 0,123 mV en fonctionnement. Les [vias](Vias.csv) diminuent de 0,31 % par rapport à H155. [H178](../178-al1/README.md) montre pourquoi la suppression supplémentaire étudiée est défavorable. Les 166 implantations et les accès de H164 restent inchangés. Le [contrôle](bilan.py) relit les rapports H179 et H182. Zéro ERC, zéro connexion restante, zéro écart de parité et zéro écart sur les quatre profils expérimentaux. Les [contraintes de fabrication](../156-distribution/Procede.md) et les 106 écarts de référence restent à traiter.

## Trois décisions caméra

1. **Garder R95 à 1 kΩ.** [H186](../186-r95/README.md) montre que 10 kΩ laisse passer tous les cas statiques à 40 mΩ de boucle mais perd la garde sur les fronts. La décharge de l’horloge est aussi plus lente. Aucun gain de référence ni de pièce.
2. **Tester les échanges hors trame sans les considérer comme une sécurité.** [H183](../183-creneau/README.md) et [H185](../185-silence/README.md) montrent une marge continue positive à 20 MHz sur H182 lorsque les sorties vidéo sont immobiles. À 30 pF externes, les fronts consomment cette marge. Au point H186 à 24 MHz et demi-capacité, 30 mΩ de boucle symétrique laissent encore un déficit de 150 µV avec le rappel actuel. La garde de 5 mV est un objectif interne, son franchissement seul ne démontre pas de panne.
3. **Qualifier séparément chaque contact.** [H175](../175-nappe/README.md) et [H177](../177-reception/README.md) montrent l’effet du partage des retours. Obtenir les résistances maximales à chaud, l’incertitude de mesure, les liaisons de masse du module, les charges et les seuils garantis. La seule valeur de boucle ne suffit pas.

Le [contrôle indépendant H184](../184-fronts/README.md) recoupe onze valeurs LTspice H174 à moins de 0,20 µV. Il reste fondé sur les mêmes hypothèses physiques. À la rédaction du bilan, le banc LTspice Front179 progresse et le journal LTspice Masse H175 ne se finalise pas après écriture des points. Les traces H175 sont conservées. Aucun de ces deux travaux n’est déclaré terminé sur la seule foi d’un résultat intermédiaire.

## Conditions avant gel de la conception

- **Séquence et défauts.** Conserver les protections. Les ADC amont ne détectent pas un interrupteur ouvert. Arbitrage requis avant de modifier l’architecture d’observation aval. Le [contrôle de repos H172](../172-repos/README.md) doit être confronté au module réel et aux défauts de [H169](../169-armement/README.md).
- **Alimentations.** Maintenir les contrôles du [bilan H173](../173-decision/README.md) concernant batterie basse, configuration usine, alimentation USB, coupure, réarmement, ESD, thermique et convertisseur. Aucune conclusion de conformité IEC par simulation.
- **Intégration.** La masse haute calculée reste à 55,561 g face à 50 g. Le dégagement d’antenne sur la carte ne qualifie ni la portée avec pince et aluminium, ni les températures peau et cellule. Pas de dérogation.
- **AMDEC.** Le [registre](Registre.csv) consolide 167 observations historiques ouvertes dont 79 sur F3. Ce sont des constats traçables aux variantes, avec recouvrements possibles. Aucun risque n’est clos par déduction.

Depuis ce dossier sous jetable.py à priorité basse, utiliser `python3 cpu.py bilan python3 bilan.py` puis `python3 cpu.py registre python3 registre.py`. Le second contrôle les admissions et reprises enregistrées de H157 à H186. Les travaux encore actifs appellent une dernière vérification après clôture de leurs journaux. [CPU H187](ChargeCPU.csv).
