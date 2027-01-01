# H181 · Quelle place reste-t-il pour AL1 sur In2 ?

Sur les axes de [H179](../179-diagonale/README.md), **aucune des trois enveloppes calculées ne descend à 98,96 mΩ**. Cette cible [H180](../180-budget/README.md) dépend du contact, du commutateur, de la charge et du régulateur. Le résultat ne préjuge pas d’un déplacement de piste, d’un changement de couche ou d’une autre épaisseur de cuivre.

| Cas | Cuivre ajouté en mm² | Recouvrement brut du V33 existant en mm² | AL1 à 20 °C en mΩ | Dont In2 en mΩ |
|---|---:|---:|---:|---:|
| [H179](../179-diagonale/AL1-0.04.csv) | 0 | 0 | 125,121 | 94,394 |
| [Plan fixe](Fixe.csv) | 0,996 | 0 | 120,905 | 90,179 |
| [Protection locale](Protege.csv) | 2,864 | 0,153 | 107,311 | 76,585 |
| [Plan ignoré](Libre.csv) | 4,185 | 0,452 | 100,293 | 69,567 |

## Méthode et limites

Le [script](potentiel.py) ajoute du cuivre **en mémoire** sur In2. Il échantillonne chaque axe tous les 0,1 mm au plus, essaie des largeurs jusqu’à 0,70 mm par pas de 20 µm et conserve 0,158 mm aux autres pistes, pastilles et vias. Le rectangle de travail limite les ajouts près des bords. Le cas protégé refuse un ajout à moins de 0,205 mm de la projection des pistes au dos déjà à l’aplomb de V33, hors GND, AL1 et V33. Le calcul du recouvrement exclut le retrait supplémentaire imposé par le futur remplissage. Les deux derniers cas exigent donc une nouvelle génération des plans avant emploi.

Le solveur multicouche H156 applique 1 A de U1.18 à U151.1, pas 40 µm, résidus inférieurs à 3 × 10⁻¹¹ A. Il isole la variation de résistance de l’aller AL1. Ces enveloppes irrégulières ne constituent ni une carte utilisable ni une borne mathématique. La piste à étudier en CAO est le cas protégé, avec contrôle du plan V33, des projections, du DRC et du bilan électrique après remplissage.

Rejouer depuis ce dossier sous jetable.py à priorité basse avec `bash suite.sh`. Le [journal](ChargeCPU.csv) conserve une erreur initiale de chemin corrigée et les trois extractions achevées. [AMDEC](AMDEC.csv).
