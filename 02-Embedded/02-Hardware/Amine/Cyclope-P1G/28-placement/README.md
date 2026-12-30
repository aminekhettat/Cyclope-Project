# Carte principale · Premier placement intégré

**État de la révision 28** — 157 empreintes placées sur quatre couches, carte de 1 mm. Les 376 liaisons manquantes interdisent toute fabrication. Le contour du lot 16, les axes J1 USB, J2 caméra, J3 pack et l’ESP32-S3 sont conservés. Le contrôle automatique vérifie les quatre positions, rotations et faces. Les nouveaux contacts J4 et J5 nécessitent encore un essai du passage des faisceaux dans la coque.

[Ouvrir KiCad](KiCad/Principal.kicad_pro) · [Schéma](Principal.pdf) · [Achats des trois cartes](achats.csv) · [Brochage et références](nomenclature.csv) · [ERC](erc.rpt) · [DRC et parité](drc.rpt)

![Vue des deux couches depuis la face avant](plan.svg)

## Comparaison des essais

|Essai|Résultat KiCad|Décision|
|---|---|---|
|Traducteurs PW, points de mesure 0,6 mm et bibliothèque initiale|[42 violations](avant.rpt), dont 30 écarts au bord et six sur U103. [Positions](avant.csv).|Revoir le placement et l’empreinte du comparateur. Cet essai ne prouve pas l’impossibilité du PW.|
|Traducteurs RJW, empreinte DGK reprise, emplacements corrigés|0 violation de géométrie, 0 écart de parité, 376 connexions à établir. ERC vierge.|Utiliser cette variante pour le routage exploratoire. Les changements simultanés empêchent d’attribuer le gain à un seul changement.|

- **U301 et U302** utilisent SN74AXC8T245RJWR, [C2859949](https://jlcpcb.com/partdetail/C2859949), en lieu et place du PW C882718. Le [lot 27](../27-format/README.md) détaille les dimensions, le décalage d’un numéro sur les 24 broches et le surcoût. Les autres MPN restent ceux du lot 26. L’ordre de grandeur des 176 positions passe à 36,04–52,22 USD avec les relevés des lots 26 et 27, hors pack, caméra, PCB, montage, faisceaux et coque. Aucun devis engagé.
- **U103** conserve le LM393LVDGKR. Les plages génériques de 0,50 mm au pas de 0,65 mm ne laissaient que 0,15 mm, sous la contrainte locale de 0,20 mm. La nouvelle empreinte reprend le [dessin TI DGK0008A](https://www.ti.com/lit/ds/symlink/lm393lv.pdf) avec 1,40 × 0,45 mm et 4,40 mm entre rangées. L’espace nominal atteint 0,20 mm. Faire contrôler la pâte et le vernis.
- **Accès au banc**. Les 24 pastilles de mesure passent de 1 à 0,6 mm, sans pâte. Elles exigent des pointes adaptées et une revue d’accessibilité après fermeture mécanique. Les ancrages traversants, l’antenne et les trous thermiques limitent les deux faces. Inspecter le corps de C9 vis-à-vis de l’ancrage USB S1 avant assemblage. Le DRC cuivre ne garantit pas la hauteur du congé de soudure.

## Lecture pédagogique du placement

Le script réserve d’abord les éléments fixes, les condensateurs critiques et les traversées. Il remplit les emplacements restants par recherche de rectangles libres. Le [placement brut](brut.csv) sert de témoin. Une affectation à coût minimal permute 106 candidats par famille de même empreinte et autorise une rotation de 180°. Le [coût cumulé](permutations.csv) passe de 966,33 à 602,32, soit une baisse de 37,7 %. Le coût ajoute 2 par changement de face à la distance en millimètres et donne un poids triple à la proximité d’une broche ciblée. Plusieurs alimentations communes ne sont pas incluses. Ce score ne mesure ni les longueurs routées ni la qualité du retour de courant.

Sur le [plan définitif de cet essai](placement.csv), suivre en priorité les nœuds LX1 et LX2, les condensateurs d’entrée et de sortie, les départs de la protection J1, la paire USB puis les horloges. Revoir les traversées du réseau TS entre J3, U101 et U103, l’écart entre R40 et C40 et l’accessibilité RF. Prévoir une référence continue, évaluer les courants de retour et vérifier l’empilage réel avant tout calcul d’impédance.

## LTspice · Influence des instruments

Le [banc sonde28](sonde28.cir) fait varier la capacité du bus, de la plage et de la sonde, la résistance du tronçon et le rappel de 2,2 kΩ. Les valeurs parasites sont des hypothèses. Les [144 mesures](sonde.csv) portent sur une ligne ouverte à drain commandé.

|Instrument|Pire montée 30–70 %|Cas dépassant 300 ns|Cas dépassant 1 µs|
|---|---:|---:|---:|
|Sans sonde|754 ns|24/48|0/48|
|10 MΩ, 12 pF|777 ns|32/48|0/48|
|1 MΩ, 100 pF|945 ns|48/48|0/48|

Conserver la mise en service à 100 kHz. À 400 pF de bus et 100 pF de sonde, la capacité totale excède déjà 400 pF. Le temps de montée seul ne valide donc pas le bus. Le modèle ne qualifie ni l’intégrité du routage ni la tenue ESD.

## Reproduction

Lancer LTspice 26.2.1 en mode batch sur sonde28.cir, puis `bash reproduire.sh` dans ce dossier avec KiCad 9.0.8, pcbnew, NumPy, SciPy et Shapely. Les scripts reconstruisent le projet sur le contour du lot 16 et remplacent les fichiers KiCad de cette étape. La comparaison relit les réseaux réels du PCB par numéro contre le lot 26, en appliquant la permutation RJW. Le contrôle de cette étape attend précisément 376 liaisons ouvertes. Repartir d’une copie pour le routage et contrôler la baisse de ce nombre indépendamment de la parité.

### Reprise du profil KiCad

La sauvegarde d’une carte vierge par pcbnew réinitialisait le projet. Le générateur restaure maintenant le profil du lot 26 après sauvegarde. Ce profil impose notamment 0,13 mm de largeur minimale, 0,15 mm de dégagement par défaut, des vias de diamètre minimal 0,40 mm et un perçage minimal de 0,20 mm. La réactivation du contrôle des contours a fait apparaître deux réserves absentes sur J4 et J5. Les nouvelles empreintes locales reprennent les marges de placement des rubans. Le DRC de cette révision est relancé après restauration.
