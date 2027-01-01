# H203 · Choix du cuivre pour le cœur de la caméra

**Conserver la distribution DVDD de H179, commune à la référence H164.** Le gain obtenu en élargissant la piste se paie par une hausse des pics en défaut. Ni le tracé actuel ni ses variantes ne garantissent que la caméra reste dans sa plage de fonctionnement en cas de défaut interne du régulateur.

| Variante | Aller à 20 °C, maillage 20 µm | Gain à 80 mA et 70 °C | Franchissements sur 54 avec précharge |
|---|---:|---:|---:|
| [H179](../179-diagonale/README.md) | 157,12 mΩ | Référence | 16 |
| [H198](../198-coeur/README.md) | 105,84 mΩ | 4,91 mV | 18 |
| [H201](../201-partiel/README.md) | 138,36 mΩ | 1,80 mV | 18 |

Les franchissements concernent une consigne de 1,50 V et une charge de 18,75 Ω dans le [banc isolé H202](../202-precharge/README.md). L’écart numérique seul ne prédit pas la tenue d’un exemplaire réel. Demander au fournisseur les limites tension-durée. L’observation aval des trois rails et le critère de protection en cas de défaut traversant de U153 restent à arbitrer. Les essais logiciels et leurs limites figurent dans [H197](../197-revue/README.md).

Le [criblage de 335 trajets](../199-vias/README.md) et la [boucle de C18](../200-boucle/README.md) ne justifient aucune suppression supplémentaire. Les [27 trajets comparés](../201-partiel/Trajets.csv) et les [vias par réseau](../187-bilan/Vias.csv) restent traçables. H201 conserve les 318 vias de H179, contre 319 sur H155. Les 106 écarts de référence, la masse haute de 55,561 g et les autres réserves de H197 restent ouverts. Aucune mise sous tension ni fabrication.

Le [registre](Registre.csv) rassemble 189 observations historiques jusqu’à H202, dont 101 en F3. Ces constats portent sur plusieurs variantes et peuvent se recouper. Sous jetable.py à priorité basse, lancer `python3 cpu.py audit python3 audit.py` puis `python3 cpu.py registre python3 registre.py`. L’[audit](audit.py) vérifie les témoins initiaux, les liens locaux, les deux maillages V33 et 486 comparaisons de pics uniformes. Le [contrôle CPU](registre.py) inclut les admissions et reprises déjà écrites de H157 à H202. Les journaux LTspice H175 et H179 étaient encore actifs à ce contrôle.
