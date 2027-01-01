# Cyclope GEN3 · H125 · Alimentation logique et sérigraphie

**Copie de travail, fabrication et mise sous tension exclues.** Le DRC de KiCad sépare les violations géométriques des connexions absentes. Les 43 connexions encore ouvertes empêchent la validation fonctionnelle.

[Recherche interactive hors ligne](Plan.html) · [Projet KiCad](KiCad/Cyclope.kicad_pro) · [PCB](KiCad/Cyclope.kicad_pcb) · [Schéma PDF](Schema.pdf) · [BOM](BOM.csv) · [Regroupement JLCPCB](Achats.csv) · [AMDEC](AMDEC.csv) · [Exigences](exigences.md)

## Décision de reprise

| Indicateur | H124 M2 | H125 |
|---|---:|---:|
| Connexions ouvertes | 44 | 43 |
| Réseaux incomplets | 29 | 28 |
| Vias traversants | 246 | 244 |
| Longueur de piste cumulée en mm | 1 679,81 | 1 692,41 |
| Alertes de sérigraphie | 119 | 0 |
| Distance projetée U1–C28 en mm, centre des pastilles VLOGIC | 3,568 | 0,409 |
| Surface du plan 3,3 V en mm² | 617,60 | 595,05 |

[ERC](erc.rpt) sans erreur ni avertissement. [DRC et parité](drc.rpt) sans violation géométrique ni écart de parité. [Extrémités manquantes](Ouverts.csv) et [comparaison exhaustive par réseau](Evolution.csv). VLOGIC est fermé sans augmenter le nombre d’ouvertures sur les autres réseaux. Les onze voies DVP restent continues. Les interruptions de SIO_C, RESETB, PWDN, des rails de la caméra et du bus AXP restent bloquantes, de même que CLK2, CT1 et LED_A rouverts sur H124.

Le [placement](Implantation.csv) conserve les 166 empreintes. C28 passe au dos de U1, D3 et D5 avancent de 0,25 mm vers J1, D3 se décale de 0,10 mm en X et R89 avance de 0,30 mm vers J1. Le [contrôle](verification.txt) compare les fichiers du schéma, la BOM, les réseaux et les autres positions à H124. Aucun remplacement de composant. WROOM N16R8, AXP2101 et trois TXU0104. Les 135 CMS utilisent 50 codes JLCPCB, avec 30 points de test et R33 non montée en plus. La disponibilité en stock et les conditions de pose restent à confirmer.

## Ce que le cuivre démontre

Le passage antérieur de VSYS empêchait de sortir la broche 15 de U1. Le détour local laisse maintenant passer un via VLOGIC à côté de cette broche. Le condensateur de 2,2 µF rejoint ce via par 1,15 mm de piste au dos. La [distance projetée](Proximite.csv) exclut la traversée de 1 mm et le retour. Le trajet complet reste à caractériser. Les essais de sortie simultanée de AL1 et AL2 n’ont pas permis de rejoindre leurs récepteurs sans perturber ADC_IO, IRQ ou Q2. Aucun via flottant n’a été conservé.

- **Puissance.** À 20 °C, la [somme des résistances](Puissance.csv) de VSYS passe de 100,39 à 103,93 mΩ. Hypothèses H123 de 35 µm externes, 18 µm internes, paroi de via de 20 µm. Les branches sont additionnées en série pour comparaison. La chute réelle dépend des courants de branche et de l’empilage retenu.
- **Plans.** GND et V33 ont chacun une composante nominale. Le [test de retrait](Plans.csv) de 0,15 mm par bord conserve 24 des 27 vias V33 près de la composante principale, contre 25 sur H124. Cette dégradation exige une reprise des étranglements.
- **Interfaces.** USB_DP passe de 44,132 à 47,551 mm de cuivre cumulé tandis que USB_DM reste à 36,088 mm. Revoir la paire et les chemins de retour des protections avant essais de programmation et d’ESD. Les [écarts vidéo](Video.csv) restent des calculs de longueur sans les délais de la nappe et des traducteurs. Aucun essai électrique ni simulation LTspice supplémentaire à ce stade géométrique.

## Lire la carte

Ouvrir [Plan.html](Plan.html) dans un navigateur. Rechercher une référence, un code JLCPCB ou un réseau. La sélection montre l’origine de la pièce et le nom imprimé sur la face correspondante. Le bouton des points de test isole les 30 TP. Le fond reprend les exports KiCad des couches de sérigraphie, de masque et de contour. La [carte des pistes](Carte.svg) recentre les noms sur les empreintes pour la lecture.

Le dessin final contient 73 références au recto et 93 au dos. Les champs hérités U4 et J2 étaient visibles sur Fab, ils ont rejoint la sérigraphie. Le lettrage mesure 0,80 mm de haut avec une largeur nominale de 0,56 mm et un trait de 0,12 mm. Les [166 références](Reperes.csv) sont présentes dans les exports. Les contrôles rectangulaires sur les couches Fab identifient 37 masquages possibles après pose. Pour 34 repères la distance à l’origine dépasse 4 mm, avec un maximum de 10,157 mm. Ce seuil sert au tri. Revoir les positions sur un tirage à taille réelle et valider la lisibilité chez JLCPCB. Le nom BLIND SYSTEMS, Cyclope GEN3, la révision et le logo blanc restent à intégrer après routage.

## Mécanique et masse

Monocarte H72 de 51,50 × 19,55 mm avec largeur locale de 20,45 mm, quatre couches, épaisseur de 1 mm. Les [jeux simplifiés](Jeux.csv) issus des volumes H121 conservent 0,30 mm au minimum, 1,635 mm au verrou ouvert de J2 et 0,767 mm au guide J3. La nappe H119 garde 0,018 mm de réserve avant tolérances, avec interférence latérale possible de 0,03 mm. L’accès sans retournement, la tenue en vibration et l’étanchéité demandent une maquette. La coque d’étude de 105,5 × 30 × 17 mm dépasse la cible de 5,5 × 1 × 1 mm hors pince. Aucun agrandissement approuvé. Vérifier la radio avec l’aluminium à 5,90 mm de l’antenne et les températures peau et cellule.

[Masse](Masse.csv) nominale héritée de 43,056 g et estimation haute de 51,044 g avec pack de 23 g, soit une marge de −1,044 g. Les différences de cuivre ne sont pas pesées. La limite réelle de 50 g tout compris reste à démontrer.

## Reproduction

Dans une copie du dépôt avec H121 et H124 voisins, exécuter `bash construire.sh`. Le script reconstruit le PCB, remplit les plans, replace les textes puis vérifie la version retenue. Il lance des DRC intermédiaires avant correction des repères. Outils utilisés KiCad 9, Python pcbnew, NumPy, SciPy, Pillow et Shapely. Les pistes et positions de texte ont été reproduites dans une seconde copie. Pour le contrôle du plan interactif, `python3 tester_plan.py` utilise Chrome avec un profil temporaire. Pour la seule vérification KiCad, lancer `bash check.sh`.
