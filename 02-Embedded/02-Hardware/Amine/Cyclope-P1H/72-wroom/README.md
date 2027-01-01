# H72 · Quel volume pour la monocarte WROOM ?

**Proposition pour maquette, dimensions à arbitrer.** Hors pince, 105,5 × 30 × 17 mm, soit +5,5 en longueur X, +1 en hauteur Z et +1 en épaisseur Y. Le [gabarit Blender](X55.blend) montre les volumes fonctionnels. Les deux rectangles verts représentent un même PCB à décrochement, les contacts de maintien sont rouges. Les volumes filaires délimitent les enveloppes. Les originaux du 30 décembre restent intacts.

[Critères](exigences.md) · [Balayage](surfaces.csv) · [USB](usb.csv) · [Cotes Z](hauteur.csv) · [Cotes Y](pack.csv) · [AMDEC](AMDEC.csv)

## Comparaison

| Coque X × Z × Y (mm) | Écarts X / Z / Y | PCB nu hors composants, longueur × hauteur courante, maximum local | Solde deux faces |
|---|---|---|---:|
| 100 × 29 × 16, témoin H70 | 0 / 0 / 0 | 42 × 19, 20,45 | −220,31 mm² avant appuis |
| 100 × 29 × 16, contour étendu | 0 / 0 / 0 | 46 × 19, 20,45 | −97,68 mm² |
| 102,5 × 29,8 × 16,4, limite de calcul | +2,5 / +0,8 / +0,4 | 48,5 × 19,55, 20,45 | +6,87 mm² |
| 103 × 30 × 17, compact | +3 / +1 / +1 | 49 × 19,55, 20,45 | +24,44 mm² |
| 105 × 30 × 17 | +5 / +1 / +1 | 51 × 19,55, 20,45 | +94,72 mm² |
| **105,5 × 30 × 17** | **+5,5 / +1 / +1** | **51,5 × 19,55, 20,45** | **+112,29 mm²** |
| 106 × 30 × 17 | +6 / +1 / +1 | 52 × 19,55, 20,45 | +129,86 mm² |

Le PCB de départ 42 × 19 strict échoue déjà sur le cuivre de U4 en [H20](../20-module/README.md). Les cotes de carte du tableau excluent l’antenne en porte-à-faux et la prise. Le **PCBA** proposé s’étend de X 6,5 à 58 et de Z −14,55 (bouche USB RFQ décalée) à +13,25 (antenne RFQ), soit 51,5 × 27,8 mm. En Y le blindage RFQ à 0,1 et J1 à 7 donnent 6,9 mm entre ces deux extrêmes connus. Relever les débords réels sur l’assemblage complet. Le PCB fait 1 mm sur quatre couches.

Les surfaces réservent les interfaces H70, 0,25 mm au bord pour le calcul de place, 0,15 autour des obstacles fixes, quatre portées côté recto et verso et le passage de la nappe et du faisceau. La règle cuivre reste 0,50 mm. Besoin mobile de 1 010,16 mm² pour les autres empreintes et le marquage H69, dont 153 repères et trois mentions. Logo exclu. La base H70 aurait un conflit d’appuis de 14,11 mm² si on y reportait les mêmes portées. La géométrie des réservations peut surévaluer ou sous-évaluer la place utile.

Sur la grille de 0,5 mm et avec J1 décalé, +2 mm en X manque encore de 10,70 mm². +2,5 est le premier solde positif. +5,5 est le premier résultat testé au-dessus de la réserve proposée de 10 % du besoin mobile. Les 11,12 % donnent de la latitude pour les sondes, les pistes, les tolérances, les congés de fraisage et les fonctions USB encore ouvertes. Aucune garantie de placement complet. Si la réduction de nomenclature libère 87,86 mm², réévaluer le 103 mm à réserve absolue comparable. À coque constante il faudrait déjà libérer 97,68 mm² pour atteindre zéro et reprendre les jeux mécaniques.

## Détail des interfaces

- **Carte et fixation.** Le bord bas est à −13,45 jusqu’à X 37 puis −12,55. Quatre [portées isolantes](appuis_usb.csv) de 1,5 × 2 mm aux extrémités, en X 6,5–8 et 56,5–58, en Z −10 à −8 et 4 à 6. Réserver 0,25 mm autour. Garde minimale aux obstacles fixes déjà dilatés de 0,15 mm, 0,29 mm avant cette réserve. Il ne reste que 0,04 mm de plus à gauche. Prévoir une butée de référence et une reprise souple opposée. Aucun serrage du module ni de la poche. Vérifier la déformation entre appuis, les vibrations et l’effort d’insertion USB. Les portées du modèle indiquent des surfaces de contact, les attaches à la coque restent à dessiner.
- **Hauteur.** Conserver le repère du PCB, descendre le fond de 0,55 et remonter le haut de 0,45. Au profil atelier H20, jeu inférieur de 0,20 et supérieur de 0,40 avec le STEP, 0,20 avec l’enveloppe RFQ plus haute. À 29,8 le STEP laisse 0,20 en haut et la RFQ zéro. À 29 mm, jeu inférieur −0,35 avant recentrage et minimum optimisé −0,20. Les parois sont supposées de 1 mm.
- **Batterie.** Décaler le pack H35 de 5,5 en X. Protection à 59,5–61,5, cellule à 61,5–103,5, paroi intérieure à 104,5. Jeux longitudinaux de 1,5 côté carte et 1 côté talon. Intérieur Y de −7,7 à +7,3. La cellule de 11 mm avec sonde et colle de 0,8, habillage et réserve de 0,5 par face laisse 0,55 mm par côté à +10 % et 0,275 à +15 %. À 16,4 mm, respectivement 0,25 et −0,025. À 16 mm, 0,05 et −0,225. Ces scénarios attendent le plan du pack protégé prémonté. Le faisceau H35 prolongé sur sa partie droite mesure 35,77 mm hors terminaisons. Garde au FR4 de 0,357 mm sur la trajectoire échantillonnée. Vérifier sertissages, rayon, frottements et démontabilité.
- **Optique et commandes.** Aucun déplacement de l’objectif. [Blender](Integration.csv) trouve 3,65 mm entre le bord et le M7, 1,25 devant l’acier et 1,107 à la courbe de nappe, sur boîtes englobantes de la coupe. Le centrage réel J2 H70 diffère encore de la RFQ de 1 mm en X et 2,05 en Z. Refaire la courbe avec le connecteur réel et son verrou. SW1, SW2, SW3 à X 46, 36, 26 et Z 5. À Y 6,3, distance à la nouvelle paroi de 1 mm, contre 0,7. Adapter la membrane sans précharge, valider toucher, course et étanchéité des deux côtés. Reporter les ancrages de pince de 0,3 en Y si conservés sur la même face.
- **USB.** Conserver la fenêtre X 39–51. L’enveloppe KiCad H35 de 10,69 mm laisse 0,655 par côté. La face de J1 à Y 7 garde 0,30 en Y. Décaler J1 et le bord local vers le bas de 0,55 pour garder la bouche à 0,50 en retrait de la surface extérieure. Vérifier prise surmoulée, joint et évacuation d’eau sur maquette. La partie ouverte à travers la paroi doit être dimensionnée sur le câble réel.
- **Antenne et aluminium.** Maintenir le dégagement en haut de carte. L’écart antenne–diffuseur RFQ de 3,91 mm demeure, comme le risque de désaccord [H20](../20-module/README.md). Les millimètres ajoutés en X ne règlent pas ce point. Avec le profil retenu, le retour aluminium à X 50 est à 9,5 mm du début du pack. Évaluer une découpe du diffuseur face à la zone RF par essais de débit et thermiques couplés. Le jeu du blindage à la plaque de 0,85 à 1,45 mm selon H20 impose de qualifier l’interface isolante, les efforts et les températures peau et cellule. Pas de conclusion thermique nouvelle.

## Vérification et limites

Les [11 essais de contour](kicad.csv) et [10 essais USB](drc_usb.csv) utilisent des copies temporaires du témoin à 105 empreintes H70. J1 seul décalé met sa patte de masse S1 en court-circuit avec V33 sur R9 et R11 et provoque deux ponts de masque. Le déplacement conjoint de ces deux résistances de 0,55 mm vers le bas élimine les quatre violations. Sur X5.5, zéro erreur de géométrie et de parité, 235 connexions à réaliser. Les dix erreurs ERC du témoin H70 restent ouvertes. Le gabarit ne remplace ni le schéma validé ni le routage final.

Rejouer depuis une copie de travail avec Blender 5, KiCad 9, Python, NumPy et Shapely 2. Les deux scènes source sont contrôlées avant et après lecture. La dernière commande crée le gabarit sans réenregistrer les originaux.

```bash
bash cao.sh "$DOSSIER_DES_SCENES"
python3 -B balayage.py
python3 -B usb.py
python3 -B chaines.py
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P gabarit.py
```
