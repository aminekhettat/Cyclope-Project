# Cyclope GEN3 · H122 · Répartition du cuivre et découplage

**Copie G de travail, non fabricable.** [Projet KiCad](KiCad/Cyclope.kicad_pro) · [Carte](KiCad/Cyclope.kicad_pcb) · [Vue des faces externes](Carte.svg) · [Schéma inchangé](../121-monocarte/Schema.pdf) · [BOM](BOM.csv) · [AMDEC](AMDEC.csv) · [Comparatif A à G](essais/README.md)

## Décision de conception

Conserver le contour monocarte H72 de 51,50 × 19,55 mm, élargi localement à 20,45 mm. Les [contrôles](verification.txt) comparent les feuilles, les réseaux des pastilles, la BOM, les positions de J1 à J3, U4 et des trois touches à H121. Les 166 références sont visibles. Même schéma, mêmes 135 pièces montées et 50 codes JLCPCB, 30 TP et R33 non montée. Stock et conditions de pose restent à confirmer.

Sur 1 mm et quatre couches, F.Cu et B.Cu accueillent les composants, In1.Cu reste réservé à GND et In2.Cu partage le 3,3 V avec des pistes. Un arbre de cuivre relie les vias 3,3 V avant remplissage. L'essai A montre pourquoi le remplissage seul ne suffit pas. Le routeur exclut les pastilles de pâte sans cuivre et sans trou de la carte des obstacles. Dans G, les deux perçages mécaniques de J1 restent protégés. Les plages thermiques sont reliées sans ajouter de perçage dans les pastilles CMS.

| Indicateur | H121 | H122 G |
|---|---:|---:|
| Connexions ouvertes KiCad | 120 | 75 |
| Réseaux incomplets | 69 | 50 |
| Ouvertures GND / V33 | 4 / 0 | 0 / 0 |
| Segments / vias | 909 / 210 | 1 159 / 220 |
| Longueur cumulée hors vias | 1 033,97 mm | 1 395,81 mm |
| Avertissements de sérigraphie | 112 | 119 |
| Erreurs ERC et écarts de parité | 0 | 0 |

[ERC](erc.rpt), [DRC et parité](drc.rpt), [liaisons ouvertes](Ouverts.csv), [réseaux](Reseaux.csv). Il reste 49 recouvrements sur cuivre exposé et 70 superpositions de sérigraphie. Le dessin SVG recentre les références pour la lecture. Il ne valide pas leur position imprimée. Aucun autre type de violation DRC signalé en dehors des connexions et du marquage. Cette itération augmente le nombre de vias de dix et laisse à reprendre les détours. Le seuil de fabrication reste zéro connexion ouverte.

## Preuves et limites

- **Plans.** [Plans.csv](Plans.csv) reconstitue les polygones internes remplis avec pistes, couronnes de vias et trous circulaires. GND et V33 ont chacun une composante au départ. Le test rétracte les contours de la moitié de la largeur examinée. À 0,50 mm les centres des 30 vias V33 restent proches de la composante principale selon le test de proximité. À 0,60 mm il en reste 16. Ce test indique des passages étroits. Il ne mesure ni impédance ni courant admissible. Les pastilles oblongues ne sont pas reconstruites individuellement. La seconde extraction, avec diamètre des vias explicite par couche et distance directe au polygone, reproduit les 16 résultats de la première.
- **Caméra.** [Distances entre centres de pastilles](Proximite.csv) sur une même face. C91 à C96 passent de 5,939 à 11,492 mm à 1,312 mm chacun. R32 passe de 18,420 mm sur face opposée à 1,644 mm de la sortie du tampon U161. Ces distances géométriques ne sont pas des longueurs de boucle. A_PCLK et PCLK mesurent 7,083 et 2,990 mm de cuivre. D5, D7 et PCLK sont les seules voies vidéo complètes sur les deux tronçons. Les commandes et la distribution DOVDD restent incomplètes. Aucune validation temporelle ou simulation supplémentaire sur cette copie ouverte.
- **Intégration.** [Jeux](Jeux.csv) recalculés à partir des 159 enveloppes mobiles et des volumes extraits de [Blender H121](../121-monocarte/Montage.blend). Le script reproduit d’abord les distances du témoin à 0,0001 mm près. G conserve au moins 0,30 mm aux appuis et boutons, 0,680 mm aux contacts de la nappe et 0,767 mm au guide J3 face aux composants déplacés. Aucun nouveau solide exact ni validation des tolérances. Les réserves H119 sur le flex, la proximité de l’aluminium, le dépassement de masse du modèle haut et la coque 105,5 × 30 × 17 mm non approuvée restent ouverts.
- **Fabrication.** Reprendre BAT en U1.33 et VSYS en U1.7, U1.17 et U1.24, vérifier la répartition réelle du courant sur chaque branche et la chute dans le plan. Replacer les échappements J2 côté caméra et la paire USB. Conserver les protections. Contrôler les dimensions de pistes et vias au regard de la fabrication JLCPCB avant de valider. La révision, BLIND SYSTEMS, Cyclope GEN3 et si possible le logo monochrome restent à placer après fermeture du routage.

## Reproduction sur copie

Depuis ce dossier, avec les fichiers H121 et le même environnement de préparation H118, exécuter `bash tester.sh` pour reconstruire le placement et le cuivre. Le script écrit dans le projet courant. Pour une lecture sans reconstruction, utiliser `bash check.sh`, `python3 -B bilan.py`, `python3 -B controle.py`, `python3 -B projection.py` et `python3 -B vue.py`. Le test optionnel `python3 -B plans.py` requiert Shapely et peut être coûteux. Outils de cette série KiCad 9.0.8, Python pcbnew, NumPy, SciPy et g++ C++20. L’index [exigences](exigences.md) maintient les allocations.
