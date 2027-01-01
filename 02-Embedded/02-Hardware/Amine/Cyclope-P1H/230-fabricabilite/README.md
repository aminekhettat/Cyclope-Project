# H230 · Fabricabilité de Cyclope H227

**Privilégier JLCPCB pour la suite de la qualification, conserver PCBWay comme solution conditionnelle. Fabrication bloquée.** Aucune piste, règle d’origine ou empreinte modifiée. Les 96 écarts KiCad restent ouverts. Aucun ne justifie à lui seul une reprise locale pour la capacité nominale JLCPCB. Le contour, la sérigraphie et les conditions réelles d’empilage exigent une décision distincte.

## 1. Comparaison à géométrie constante

Carte [H227 Liaisons](../227-sda/Liaisons/Cyclope.kicad_pro), commit 34b15c6. FR4 quatre couches, 1,00 mm, modèle à 35 µm externes finis et 18 µm internes. Les [empreintes de fichiers](Sources.csv) identifient la carte et les rapports. Les [96 lignes](Ecarts.csv) indiquent objets, coordonnées du premier objet, identifiants, mesures KiCad, seuils et marges. La colonne PCB18 suppose une offre spéciale à 18 µm internes. PCB35 suppose le laminé publié à 35 µm internes. Dans les deux cas, les faces partent de 17,5 µm avant métallisation, assimilés à la classe 18 µm.

| Écart de référence | Nombre | H227 en mm | JLCPCB | PCBWay en procédé normal |
|---|---:|---:|---|---|
| Largeur externe | 3 | 0,110 | 0,090 | 4 mil, réserve 8,4 µm |
| Largeur In2 | 26 | 0,110 | 0,090 pris comme filtre multicouche | 4 mil dans les deux cas |
| Jeu externe | 5 | 0,145 à 0,1483 | 0,100 vers pad, 0,090 entre pistes | 5 mil, réserve minimale 18 µm |
| Jeu In2 | 40 | 0,110 à 0,140 | 0,090 au filtre | 4 mil à 18 µm. À 35 µm, 34 sous les 5 mil normaux |
| Bord fraisé | 22 | 0,300 à 0,410 | 0,200 | 0,250 |

**Marge interne.** La référence reste à 0,13 mm de largeur, 0,15 mm d’isolement et 0,50 mm de retrait. Les 96 observations passent le filtre numérique JLCPCB. Le [tableau officiel JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) donne 0,09 mm au multicouche 1 oz, sans détailler la compensation de chaque face. Confirmer le procédé à 0,5 oz interne. Les zéros [expérimental](../227-sda/experimental.json) et [0,11 avec bord 0,30](../227-sda/030.json) n’effacent aucun écart de référence.

**Confirmation fabricant.** Le filtre de revue signale une réserve inférieure à 10 µm, choix interne sans effet sur les règles. PCBWay à 18 µm internes donne 40 marges faibles et 56 marges internes. À 35 µm, 34 jeux réclament la classe supérieure 4/4 mil ou une correction si la classe normale est imposée, 33 autres lignes ont une marge faible et 29 une marge interne. Le manque maximal en classe normale est de 17 µm. Appliquer les [capacités PCBWay, tableau avancé, lignes 13 à 19](https://www.pcbway.com/capabilities.html) avec 1 mil égal à 25,4 µm. Les valeurs sont des seuils de conception avant compensation, sans soustraction supplémentaire des tolérances usine.

## 2. Deux corrections indispensables avant libération

- **Contour.** Les six segments donnent 51,50 × 19,55 mm et un élargissement à 20,45 mm sur 30,50 mm. L’angle rentrant (107,00 mm, 82,55 mm) est vif. Le [guide de fraisage JLCPCB](https://jlcpcb.com/blog/pcb-board-outline) impose au moins R0,40 mm. [R0,50 proposé](Fraisage.csv) conserve l’enveloppe et ajoute 0,05365 mm², avec une saillie diagonale de 0,207 mm et 0,40 mm de partie droite restante. Vérifier le volume de coque, le rayon PCBWay et le détourage avant de modifier le dessin. Fraisage CNC uniquement. Dix-huit observations seraient sous 0,40 mm en rainurage JLCPCB. Détourage courant ±0,20 mm chez les deux fabricants, option JLCPCB ±0,10 mm à confirmer. Épaisseur totale de 0,90 à 1,10 mm selon la tolérance de 10 %.
- **Identification.** Les [166 références visibles](Reperes.csv), dont 71 au recto et 95 au verso, et deux textes ont 0,80 mm de hauteur et 0,12 mm de trait. JLCPCB indique 1,00 et 0,15 mm. [PCBWay](https://www.pcbway.com/helpcenter/design_instruction/How_to_make_my_silkscreen_clear_and_beautiful_on_PCB__.html) indique 0,80 et 0,15 mm. Le [DRC additionnel](Legende.json) en copie temporaire conserve les 96 écarts et relève 168 hauteurs et 168 épaisseurs insuffisantes. Les 95 proximités entre sérigraphies à 0,15 mm sont une alerte interne de placement. La distance JLCPCB de 0,15 mm concerne les pastilles, pas chaque paire de caractères. Corriger aussi la mention H156 lors du gel. Garder tous les repères et contrôler l’épreuve, y compris les distances aux ouvertures de masque.

## 3. Perçages et assemblage

| Contrôle | Constat et décision |
|---|---|
| 318 vias 0,20/0,40 mm | Anneau 0,10 mm. JLCPCB accepte la différence diamétrale de 0,20 mm, mais indique un supplément sous 0,45 mm pour ce trou. PCBWay demande 5 mil en normal, 4 mil en difficulté moyenne. Manque radial de 27 ou 1,6 µm. À trou constant, diamètres théoriques 0,454 ou 0,4032 mm. Confirmer l’acceptation ou reprendre les anneaux avant PCBWay. Aucun élargissement automatique. |
| 12 trous U4.41 | Anneau 0,15 mm au minimum PTH JLCPCB, sous 0,20 mm recommandé. Si PCBWay les traite en composants, les 8 et 6 mil demandent 0,2032 ou 0,1524 mm. Neuf trous à 0,300499 mm de V33 pour 0,300 mm demandés. La réserve nominale de 0,499 µm ne garantit pas la coupe. |
| J1 | Quatre lumières métallisées de 0,60 × 1,20 ou 1,70 mm, anneau 0,20 mm. Deux au rapport longueur/largeur minimal de 2 chez JLCPCB. En classe composant PCBWay normale, il manque 3,2 µm d’anneau, la classe 6 mil passe. Deux NPTH de 0,65 mm. |
| Cuivre étranger | Sur [672 contrôles internes](Jeux.csv), minima via 0,250, PTH 0,300499 et NPTH 0,2505 mm. Sur [672 contrôles vers pistes externes](Faces.csv), minima 0,250, 0,310 et 0,270 mm, face à 0,20, 0,28 et 0,20 mm. |
| [Entre perçages](Intertrous.csv) | Via–via 0,350 mm, PTH–PTH 0,689949 mm, via–PTH 0,488426 mm. Au-dessus des filtres JLCPCB 0,20/0,45 mm et PCBWay 11/16 mil, y compris en appliquant la plus forte valeur au cas mixte. |
| [Pâte](Pate.csv) et [CMS](Pastilles.csv) | Aucun trou recouvert par la pâte locale. Jeu minimal de 0,20 mm entre pastilles CMS de réseaux distincts. [Couverture](Thermique.csv) de 47,93 % sous U4 et 63,06 % sous U1. Confirmer absorption par les trous, bouchage, compensation de masque, pochoir et panneau d’assemblage double face. |
| Même réseau | JLCPCB publie 0,25 mm entre pistes de même net. Sur [447 rapprochements bruts](MemeNet.csv), la prise en compte du cuivre rempli laisse [12 paires à examiner](Fentes.csv). Aucune paire restante ne présente de tronçons parallèles se faisant face sur une longueur positive. Le contrôle utilise une coupe entre axes, sans garantie sur toutes les encoches. Confirmer le traitement CAM, notamment VSYS et DOVDD. |

Le trou de via de 0,20 mm donne un rapport nominal de 5 sur 1. La position publiée est ±0,075 mm. JLCPCB donne une moyenne de métallisation de 18 µm et une tolérance PTH de −0,08/+0,13 mm. PCBWay donne 18 à 25 µm et ±0,08 mm en tableau général, ±0,075 mm dans le tableau avancé. Distinguer outil, trou fini et minimum local. Obtenir ces trois valeurs et les sections minimales de piste après gravure avant de valider les pertes. La tolérance de largeur de ±20 % donnerait 88 µm en bas de plage pour 110 µm dessinés.

## 4. Empilage et décision

Le [sélecteur JLCPCB](https://jlcpcb.com/impedance) et le tableau de capacités offrent les paramètres recherchés. La coupe exacte 1 mm, le cuivre initial externe, la compensation et les diélectriques ne sont pas contractualisés. Les [structures PCBWay 23 à 25](https://www.pcbway.com/multi-layer-laminated-structure.html) à 1 mm et 1 oz fini externe utilisent 1 oz interne. Les taux de cuivre [estimés](Masse.csv) sont de 85,37 % et 51,76 % des 1 034,275 mm². Confirmer le choix de stratification face à cette dissymétrie. Passer à 35 µm ajoute environ 0,216 g de cuivre à matériaux restants constants et aggrave deux scénarios de défaut étudiés en [H220](../220-defaut/README.md). Ne pas substituer cet empilage.

Calculs sur copie en mémoire. Sous jetable.py à priorité basse, appeler successivement `python3 cpu.py nom python3 nom.py` pour percages, pate, classer, legende, faces et bilan. [Journal CPU](ChargeCPU.csv), [AMDEC](AMDEC.csv). Sources publiques consultées le 1er janvier 2027, sans dépôt de fichiers ni contact fournisseur. Aucun dossier de fabrication généré.

### Contrôle complémentaire du vernis

[Mesure KiCad](Masque.csv) par `python3 cpu.py masque python3 masque.py`. Sur les 168 textes, 39 au recto et 34 au verso passent sous 0,15 mm face à l’ouverture de vernis la plus proche. Minimum de 0,0732 mm entre R38 et C92.2. Le [script](masque.py) polygonise les marquages et 561 pastilles sur leurs faces de masque, sans expansion, avec vias couverts et approximation extérieure de 0,1 µm par contour. Ces 73 observations sont distinctes des 95 proximités entre sérigraphies. Replacer les textes concernés lors de la correction de taille et contrôler à nouveau avant gel.
