# H267 · Masse de H227 et budget au contact

**Les 50 g tout compris restent à démontrer.** Avec la plaque compacte, le pack de 23 g hors faisceau et la coque X5.5, les plafonds modélisés dépassent la limite de 1,055 à 1,603 g pour le cuivre interne annoncé à 18 µm. Un pack de 27 g ajoute encore 4 g. Aucun crédit de masse attribué à une suppression de protection ou de pièce de maintien.

## Enveloppe mécanique retenue pour le calcul

La [géométrie de référence](../227-sda/Liaisons/Cyclope.kicad_pcb) occupe 1 034,275 mm². La coque X5.5 de 105,5 × 30 × 17 mm dépasse le gabarit d’origine de 5,5 / 1 / 1 mm. Sa validation reste ouverte. La colonne Marge_coque100_g de [Couplage](Couplage.csv) remplace uniquement la masse de coque par celle du modèle 100 × 29 × 16 mm. Elle ne démontre ni les jeux mécaniques ni les températures dans cette coque.

## Masse par produit avec kit compact

Les [60 combinaisons](Produit.csv) incluent pince, caméra, nappe, pack protégé avec sonde, faisceau, PCBA, joints, fixations, finition, aluminium, isolant, pâte, tirette de 20 mg et 100 mg d’incertitude de pesée. Les masses des packs 22 et 24 g servent aux scénarios nominaux, 23 et 27 g aux limites hautes. Le nominal ne constitue pas un critère d’acceptation.

| Cuivre interne nominal | Scénario | PCB nu | PCBA | Produit léger avec incertitude | Produit lourd avec incertitude |
|---|---|---:|---:|---:|---:|
| 18 µm | Nominal | 2,308 g | 6,661 g | 43,234 g | 45,234 g |
| 18 µm | Contour haut | 2,826 g | 8,636 g | 51,055 g | 55,055 g |
| 18 µm | Plein | 3,373 g | 9,183 g | 51,603 g | 55,603 g |
| 35 µm | Nominal | 2,478 g | 6,831 g | 43,404 g | 45,404 g |
| 35 µm | Contour haut | 3,031 g | 8,841 g | 51,260 g | 55,260 g |
| 35 µm | Plein | 3,672 g | 9,482 g | 51,901 g | 55,901 g |

**Critère de réception proposé.** Pour la compacte, la somme pack hors faisceau, coque nue et PCBA équipé doit rester sous 42,015 g (arrondi par défaut) en gardant les autres postes hauts. Avec un pack de 23 g et une coque de 10 g, il reste 9,015 g pour le PCBA. Mesurer ces trois masses séparément puis vérifier le produit complet avec son incertitude. Une coque de 10 g couvre le scénario Contour haut avec une marge de 0,380 g en 18 µm et 0,175 g en 35 µm. Le scénario Plein manque encore de 0,168 ou 0,466 g. Ni la disponibilité d’un pack conforme de 23 g ni une coque résistante et étanche de 10 g ne sont établies.

## Reconstruction et incertitudes

Après remplissage KiCad en mémoire, les [surfaces nettes](Faces.csv) couvrent respectivement 29,24 %, 85,37 %, 51,76 % et 25,97 % de la surface sur F, In1, In2 et B. Les 318 vias et les 16 trous métallisés participent aux [parois](Parois.csv). Les deux trous non métallisés sont déduits des surfaces. Les surfaces internes concordent à 0,001 mm² près avec [H230](../230-fabricabilite/Masse.csv). La première exécution a révélé un conflit de nom entre la carte et une extrémité de segment du contour. Le script conserve maintenant une référence distincte à la carte.

- [Nominal](Carte.csv) utilise la géométrie dessinée à 1 mm, les feuilles externes de 35 µm, les parois de 18 µm et 70 mg de finition. La masse de diélectrique est corrigée du volume de cuivre et des perçages. Les tubes remplacent la fraction des feuilles qui les recoupe.
- Contour haut applique 1,1 mm, 0,2 mm supplémentaires par bord selon H74, entièrement couverts, 40 µm externes, 20 ou 40 µm internes, 25 µm aux parois et 150 mg de finition. Les largeurs sur la surface d’origine sont nominales. Ce scénario ne borne pas le surcuivrage latéral.
- Plein teste les mêmes épaisseurs en couvrant les quatre couches à 100 %, en comptant les parois en excès et en retirant tout crédit de perçage. Ce majorant dépend toujours des plafonds d’épaisseur, de densité, de finition et de perçage supposés. Aucune tolérance contractuelle obtenue.

Les postes de [H74](../74-masse/postes.csv) sont repris avec la pince de [H78](../78-autonomie/masse.py) et la tirette de [H81](../81-prise/README.md). La densité du diélectrique varie de 1,85 à 1,95 g/cm³ et celle du cuivre vaut 8,96 g/cm³. Le calcul remplace intégralement le poste PCB nu. Les corrections successives de masse du cuivre de H155 à H227 ne sont donc pas rajoutées. Le supplément des 51 pièces de [H154](../154-chgled/bilan.py) reste estimé à 5 mg par pièce au nominal et 10 mg en haut. Les plafonds de brasure, de pince PA11 et de connectique restent à peser.

## Thermique et décision

Le [calcul de H240](../240-contact/Cycles.csv) à 35 °C, cinq images par seconde, contact ajusté et cuivre chaud J donne 41,06 °C au point local et 40,18 °C à la cellule avec la compacte. Les cinq montages dépassent la cible de travail de 37,35 °C. Même si la masse était tenue, le profil continu resterait à corriger. Aucune nouvelle simulation Blender pendant les calculs électriques. Aucune qualification de fabrication.

Sous environnement jetable à priorité basse, exécuter successivement les commandes ci-dessous. [Suivi CPU](ChargeCPU.csv) et [contrôle de lecture](ChargeLecture.csv).

```bash
python3 cpu.py kicad python3 cuivre.py
python3 cpu.py masse python3 masse.py
python3 cpu.py verifier python3 verifier.py
```
