# H116 · Le retour de J2 permet-il de reprendre l’hypothèse de 1 nH ?

**Conclusion.** La géométrie disponible ne démontre pas 1 nH pour le retour commun. Conserver le module comme candidat et obtenir la coupe du flex avant de figer J2. Privilégier un flex doté d’une référence de masse continue reliée aux deux extrémités, si cette variante existe et tient dans la coque. Un seul contact DGND à la sortie du flex peut encore limiter le résultat. Aucun composant ajouté et aucun nouveau routage.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Relevé KiCad](kicad.txt) · [Brochage](j2.csv) · [Résultats](verification.txt)

## Observations sur la carte témoin

Le [plan IADIY v0.9](https://www.iadiy.com/image/catalog/IADIY/products/camera-module/fpc-dvp-camera-module/DCM3M120M7/fpc-dvp-camera-sensor-module-DCM3M120M7.pdf) distingue AGND en 2 et DGND en 15. Le script KiCad contrôle les 24 nets du témoin P1E et le pas de 0,5 mm. PCLK est à 1 mm de DGND, VSYNC à 4 mm et D2 à 3,5 mm. Ces distances entre centres au connecteur ne décrivent pas le chemin sur la nappe.

Sur cette carte à quatre couches, J2 est sur B.Cu. Les zones internes sont GND sur In1.Cu et V33 sur In2.Cu. La piste DGND de 0,16 mm atteint le via de perçage 0,20 mm après 1,973 mm de segments. La piste AGND atteint son via après 0,983 mm. La longueur inclut le tronçon sur la pastille. Pour la future face commune de J2 et J3, placer le plan GND directement sous les pistes DVP, raccourcir la reprise de J2.15 et contrôler le remplissage réel sous chaque trajet. Vérifier également l’autre face, l’antenne et les boucles de conversion avant tout changement d’empilage. Aucun échange de couche appliqué au témoin.

## Résultats sur le premier front descendant

À 2,8 V, les sorties passent entre 0,14 et 2,66 V en 4 ns. Dix sorties montent à la descente de PCLK. Les valeurs sont les minima PCLK calculés sous LTspice avec couplages capacitifs. Nappe de 21 mm, rayon équivalent de 0,05 mm, hauteur du plan idéal de 0,10 mm, supplément commun de 1 nH et charge de 7,5 pF hors lignes.

| Référence simulée | Pilote 35 Ω | Pilote 65 Ω |
|---|---:|---:|
| Un seul conducteur de retour en 15 | −398 mV | −132 mV |
| Plan idéal | +118 mV | +140 mV |
| Témoin à 55 Ω sans mutualité de nappe | +118 mV | +140 mV |

Le pilote de 65 Ω de H115 ne résout donc pas à lui seul un mauvais retour. Sur les variantes à [capacité fixe par voie](sensibilite.csv), 40/48 cas à conducteur unique et 0/96 avec plan passent sous zéro. En [capacité couplée](sensibilite_tem.csv), les comptes deviennent 41/48 et 0/96. Le minimum de cette dernière famille avec plan vaut +67,5 mV. Un seul cas dépasse le repère de rebond de 1,08 V après passage sous 0,56 V dans le premier calcul et aucun dans le second. Le risque de double front dépend du modèle et du seuil réel.

## Limites du modèle

- [Calcul](modele.py) de l’inductance partielle de deux filaments parallèles de longueur l et distance d en mm par intégration du noyau de Neumann. P(d) = 0,2 × [l asinh(l/d) − √(l²+d²) + d] en nH. Utiliser un rayon équivalent sur la diagonale. Pour un retour unique g, Lij = Pij − Pig − Pgj + Pgg. Pour un plan infini, soustraire la contribution de l’image à 2h de la source. Les conducteurs suivent le pas de J2 sur toute la longueur par hypothèse. La masse analogique et les autres broches ne participent pas au retour dans le cas à fil unique.
- Ajouter aux [matrices](matrices.csv) de nappe la piste témoin H103 sous forme concentrée et une inductance commune qui représente la transition. Les termes mutuels diffèrent selon les voies. Ils ne s’additionnent pas au modèle de nappe de H115 et ne sont pas assimilables à une inductance commune mesurée.
- Deux hypothèses de capacité. D’abord TD/55 Ω pour chaque ligne, puis [C = TD² L⁻¹](capacites.py) pour la nappe en milieu homogène à 6 ps/mm. Balayage à 13 et 21 mm, rayons 0,04 et 0,06 mm, hauteurs 0,08 et 0,15 mm, supplément commun 0,2, 1 et 2 nH, deux forces et deux sens de VSYNC. Les 13 mm représentent une sensibilité à une longueur plus courte. Le tronçon sous support de H04 ne définit pas la longueur électrique.
- Les deux bancs LTspice [fixe](nappeH116.log) et [couplé](coupleH116.log) rejouent chacun douze cas nominaux. Sur [264 traces](ecarts.csv), écarts maximaux au calcul indépendant par équations d’état de 8,10 et 9,26 mV par excès. Même modèle physique, deux solveurs. Les 288 variantes de sensibilité sont calculées par équations d’état. Ce modèle concentré ignore les réflexions distribuées, les protections non linéaires, les pertes du cuivre et le détail du connecteur. La fenêtre de 40 ns ne qualifie pas le front de capture.

## Décisions à instruire

Obtenir la révision du module, le dessin des pistes, l’empilage du flex, la continuité des plans aux deux bouts, la liaison AGND/DGND, la longueur électrique, l’épaisseur de languette et le rayon de pli admissible. Vérifier le sens de contact, l’accès au verrou et le décalage de 2,50 mm de [H04](../04-camera/README.md) avec le plan réel. Conserver les NC libres. Mesurer sur mire avec la nappe montée et après vibrations selon [H115](../115-motifs/README.md). Toute variante de flex impose une nouvelle vérification de masse et de souplesse avant décision.

Pour reproduire, exécuter kicad.py avec pcbnew, puis modele.py, capacites.py et controle.py avec NumPy. Lancer LTspice en batch sur les deux CIR. Placer les journaux ici et exécuter `python3 recouper.py DOSSIER` avec les CIR et RAW correspondants dans DOSSIER.
