# H70 · Commandes, connecteurs et accès de maintenance

**Décision.** Étudier les trois commandes au pas de 10 mm et conserver TP9. La projection corrige l’alignement de SW1 et le repérage de la batterie. Elle montre aussi que placer tous les textes après implantation laisse trop de repères sans emplacement. Reprendre conjointement empreintes et marquage avant routage. Aucun changement de la carte produit ou des originaux Blender.

[Critères](exigences.md) · [Positions](positions.csv) · [Ouvertures et surfaces](reservations.csv) · [AMDEC](AMDEC.csv)

![Surfaces réservées et conflits de marquage](diagnostic.svg)

## 1. Deux périmètres à distinguer

Le dessin montre le témoin P1E avec remplacement du connecteur selon H35. Il contient 84 composants et 21 points de test. L’étude de charge finale utilise séparément les 153 repères de H68. Les 10 nouveaux points de test et l’ensemble des nouvelles fonctions ne sont donc pas physiquement implantés sur le témoin.

Les coordonnées X et Z viennent des [volumes RFQ](../01-faisabilite/Integration.csv). Les deux faces partagent le même axe X dans la vue par transparence. Sur la carte réelle les inscriptions arrière se lisent par l’autre côté. La projection utilise le décrochement de 1,45 mm avec quatre couches et une garde cuivre au bord de 0,50 mm. Le [jeu mécanique H20](../20-module/tolerances.csv) reste négatif aux tolérances cibles.

## 2. Essais de placement sur copie KiCad

| Élément | Déplacement en mm | Résultat et réserve |
|---|---|---|
| SW1, SW2, SW3 | X de 40, 33 et 26 vers 46, 36 et 26. Z de 4,9 vers 5 | SW1 centré sur le gabarit. Deux actionneurs additionnels, étanchéité et distinction tactile à modéliser |
| J2 | X de 13 à 13, Z de −2,50 à −2,05 | Garde de 0,50 au bord supérieur. Il reste 1 mm en X et 2,05 mm en Z par rapport au centre RFQ |
| J3 | JST ACH sur la face arrière à 22 et −0,4 | [Hypothèse H35](../35-pack/README.md) et contrôle du signe de polarité |
| TP9 | De 17 et −7,2 vers 19 et −7,6 | BTN3 conservé, marge du corps de sonde de 0,245 |
| R25 du témoin | 18,3 et 5,95 | Dégage le signe BAT+. Ce rappel historique du bus caméra ne fixe pas le choix électrique H68 |

La [première tentative](essai.rpt) à X = 14 pour J2 a provoqué trois violations dont un contact GND avec TP9. Avec les pastilles historiques culminant à Z = 6,05, un déplacement de 2,50 vers le haut aurait donné Z = 8,55 pour une limite de cuivre à 6,50. La course admissible est de 0,45. Revoir la position de la nappe et son verrou avant d’adopter cette implantation.

Le signe + du connecteur historique était resté à l’avant. Les [deux signes](orientation.csv) sont maintenant à l’arrière, à la hauteur de la première pastille de leur connecteur respectif. Confirmer l’orientation sur la paire réelle et sur le dessin de fabrication. Les [distances directes entre centres des pastilles actives et TVS](esd.csv) passent de 3,624 à 1,50 pour SW1 et SW2, et à 2,20 pour SW3. La longueur routée et la boucle de masse restent à contrôler. Aucune qualification IEC déduite de ces distances.

## 3. Résultats électriques et accès

[ERC](erc.rpt) avec dix erreurs de broches non connectées sur le schéma historique adapté. [DRC corrigé](corrige.rpt) avec zéro erreur géométrique et zéro écart de parité. Les 235 connexions ouvertes sont attendues sur la copie dont les pistes, vias et zones ont été retirés. [Contrôle après ajout des repères placés](drc.csv) sans alerte de sérigraphie. Le contrôle ne signale pas automatiquement les noms manquants.

- [21 points de test](sondes.csv) sur la face arrière. Pointe de 0,5 mm et corps de 1,3 mm de diamètre, erreur latérale de 0,15 mm. Marges minimales de 0,10 mm sur la pointe et 0,175 mm sur le corps. La plus faible marge projetée avec les fils vaut 0,294 mm sur TP8. Le calcul porte sur la carte ouverte. La fiche du pack, la nappe montée et le gabarit simultané restent à valider.
- [Trajet H35](faisceau.csv) à Y = 6,4 mm et décalage Z de −0,35 mm. Trois fils de rayon 0,315 mm, réserve numérique de 0,028 mm. Jeu minimal de 0,212 mm sur J1. Reprendre le calcul avec les hauteurs réelles, les tolérances, le maintien et les vibrations. Le départ dans la fiche J3 est exclu du calcul.

## 4. Place pour les inscriptions

Sur P1E historique, les ouvertures de masque sont bornées par les rectangles des pastilles et leur expansion. S’ajoutent les corps Fab, le marquage permanent, les volumes RFQ, la nappe et les vias réservés sur les deux faces. Les réservations sont réunies pour éviter les doubles comptes. Le contour H20 est commun aux essais. Les lignes Jeu du tableau sont des scénarios alternatifs avec retrait de bord de 0,25 mm. Le scénario à 0,15 mm de garde laisse 442,68 mm² sur le témoin routé et 880,87 mm² avec les sept interfaces seules.

Sur la copie recalée sans routage et avec les fils, il reste 526,29 mm² avant inscription. Le [placement des textes](marquage.csv) recherche des cellules horizontales et verticales tous les 0,10 mm sur la même face, à 3 mm maximum du rectangle du composant. Il reprend les largeurs de H69 et 1,10 mm pour les noms historiques absents. Une seule candidature par case de présélection de 1/3 mm et par orientation. L’algorithme privilégie J3, les mentions produit et les interfaces puis les repères ayant peu de solutions.

**38 inscriptions placées sur 108**, dont les trois mentions produit et quatre points de test. Les deux signes de polarité sont comptés séparément. 24 inscriptions sans cellule et 46 en conflit. Ce résultat heuristique ne constitue pas un maximum. Contrôler aussi les risques de confusion visuelle entre D7 et D8 et de lecture des marquages sous les fils. Les 70 inscriptions manquantes restent obligatoires.

Le [budget de la variante complète](budget.csv) réserve J1 à J3, U4, D6 à D9 et les trois boutons, la nappe et les trois fils. Les autres composants conservent leurs rectangles H69. Avec 0,15 mm de garde, 789,85 mm² restent pour les éléments mobiles et les textes. H68 demande 489,32 mm² pour les éléments mobiles et 520,84 mm² pour les inscriptions compactes, soit 220,31 mm² de déficit estimé. La projection des fils est volontairement exclue même si certains composants bas pourraient passer dessous. La garde au bord, les fils et les obstacles expliquent pourquoi la réserve diffère de H69. Rechercher des composants intégrés et co-optimiser les textes avec le placement sans dégrader les protections.

## Reproduction

Depuis ce dossier, avec KiCad 9.0.8, pcbnew, NumPy et Shapely 2.2, lancer `python3 -B marquage.py`. Le script opère sur des copies temporaires, exécute ERC, DRC et parité, génère les tableaux et le dessin. Les feuilles historiques restent intactes. Aucune nouvelle fonction électrique introduite dans cette étude géométrique.
