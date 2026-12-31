# H19 · Revue de faisabilité monocarte avant routage

**Routage suspendu.** Le contour de départ échoue avec le module P1E. Le contour historique touche le boîtier au nominal. Aucune variante complète ne dispose encore d’une preuve d’intégration ou d’arrêt sûr. Les fichiers d’origine restent inchangés.

[Projection des deux faces](projection.svg) · [Pastilles](pastilles.csv) · [Essais KiCad](contour.csv) · [BOM par repère](nomenclature.csv) · [Quantités par code](codes.csv) · [Coûts](couts.csv) · [AMDEC](AMDEC.csv)

## Quel est le coût de chaque choix ?

Même unité de comptage pour toutes les lignes, une pièce par repère codé et une référence par code catalogue distinct. Les 21 points de test en cuivre de P1E occupent de la place sans achat de composant. Pack, faisceau, module caméra sur nappe, boîtier et assemblage sont hors chiffrage. Les prix proviennent des deux extrêmes publiés par fiche, sans quantité commune garantie.

|Option|Codes|Pièces|USD composants|Somme des rectangles avec tests, mm²|
|---|---:|---:|---:|---:|
|P1E implantée, relue depuis P1F|34|84|8,72–13,81|1 136|
|P1G témoin multicarte refusé|66|208|hors comparaison tarifaire|hors monocarte|
|A, AXP2101 et ses sorties caméra avec coupures et mesure|46|122|11,28–18,00|1 298|
|Ac, AXP2101 et trois LDO indépendants|46|116|11,25–17,77|1 286|
|B, BQ25628 et MAX17048 avec les mêmes trois LDO|50|116|14,05–21,78|1 266|

**Ac et B isolent l’effet de la gestion d’énergie.** À caméra identique, chacune ajoute 32 pièces à P1E. Ac économise quatre références et 2,80 à 4,02 USD par comparaison des bornes correspondantes. B économise environ 20 mm² de rectangles, notamment grâce à une autre réserve SYS. La tenue de SYS à charge égale reste à démontrer. L’écart de 92 pièces avec P1G inclut le changement de périmètre et les fonctions ouvertes. Il ne constitue pas un gain qualifié.

- Les deux variantes reprennent J1 et ses protections, J2, J3, U4, touches, LED, ponts et rappels P1E. Elles conservent C12/R14 sur ESP_EN et un seul exemplaire de C21 et C22 dans [H07](../07-conversion/README.md). C17 à C19 restent provisionnés en attendant le détail du module. Les repères identiques attestent seulement le même code. Le câblage et les affectations des GPIO devront être revus.
- Le verrou [H12](../12-verrou/README.md) ajoute 17 pièces dans les trois hypothèses. Le retirer imposerait de prouver sur panne et appui bloqué que le PMIC seul interdit tout redémarrage. [H16](../16-dvp/README.md) remplace deux rappels, en ajoute deux et provisionne le tampon MCLK avec ses trois passifs. R32 occupe déjà la position série. La commande de désactivation reste à affecter.
- A maintient trois capacités de sortie P1E et ajoute trois TPS22917, trois rappels bas et trois ponts filtrés. Ce chiffrage du montage 1 % en échec [H14](../14-camera/README.md) illustre la pénalité de contrôle. Les neuf pièces de mesure ne suffisent pas à protéger la caméra. Ac substitue douze pièces [H15](../15-ldo/README.md) à ces dix-huit pièces. L’intérêt est de dissocier les tensions caméra du profil usine. La surveillance aval reste à résoudre dans les deux cas.
- A et Ac maintiennent C28, R5, R6 et le réservoir SYS P1E, faute de justification pour les retirer. Les limites du [bus AXP](../02-axp/README.md) et les valeurs usine restent éliminatoires avant qualification. B remplace ces fonctions par [H11](../11-puissance/README.md) et deux pièces de jauge provisoires. Les rappels de gestion 2,2 kΩ sont déjà comptés en R12 et R13. Vérifier les retours hors alimentation et le mode de la jauge avant validation.
- [Catalogue](catalogue.csv) de 57 codes, correspondance exacte du MPN et état InStock à la consultation pour chacun. Aucun engagement de stock, de variante usine, de coût assemblé ou de disponibilité en série. L’écart tarifaire justifie d’instruire Ac en priorité si le profil AXP est prouvé. Conserver B pour comparaison indépendante. Le [témoin BQ24074](../05-comparaison/README.md) reste une référence de fonctions.

## Pourquoi 42 × 19 mm échoue avec ce placement

![Extraction KiCad et coupe RFQ](projection.svg)

[X/Z RFQ](../01-faisabilite/Integration.csv) en mm. X de 9 à 51 et Z de −12 à 7. Le fond intérieur atteint Z = −13,50 au droit du module. Les pastilles U4 vont de −12,95 à +6,01. Celles de 15 à 26 sortent du rectangle. Avec [0,20 mm au bord fraisé JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities), la hauteur minimale pour ces seules pastilles est 18,96 + 2 × 0,20 = 19,36 mm. La translation minimale de +1,15 mm dépasse la translation maximale de +0,79 mm. La rotation de 90° présenterait 19,00 mm de cuivre avant marges. La conclusion porte sur cette empreinte et les orientations orthogonales.

Le projet P1E impose **0,50 mm**, règle maintenue dans les sept essais. Chaque copie reprend les pistes, vias, composants et schémas. Pour les six variantes, seuls le bord et les contours de zones suivent le décrochement entre X = 19 et 37, avec nouveau remplissage.

|Extension sous U4, mm|Erreurs de bord|Jeu nominal au fond, mm|
|---|---:|---:|
|0|42|1,50|
|1,15 / 1,25 / 1,30 / 1,40|12 chacune|0,35 / 0,25 / 0,20 / 0,10|
|1,45|0|0,05|
|1,50 historique|0|0|

Les 42 violations incluent le cuivre routé. Elles ne correspondent pas à 42 pastilles. Zéro non-connecté et zéro erreur de parité aux sept essais au filtre erreurs. [ERC](erc.rpt) commun aux sept contours, dix erreurs préexistantes sur le témoin. Aucune validation ERC ou DRC intégrée de A, Ac ou B.

La tolérance normale de fraisage ±0,20 mm suffit à rendre négatif le jeu de 0,05 mm. Même en remontant tout le module, 0,25 mm de jeu d’antenne nominal [H01](../01-faisabilite/README.md) limiterait le jeu équilibré à (0,25 + 0,05) / 2 = 0,15 mm avant tolérances. Ce calcul optimiste suppose la translation libre. Il ignore l’adhésif, la fixation et la tolérance du boîtier. Étudier une autre empreinte ESP32-S3 compatible ou une optimisation locale de la marge au bord avant arbitrage. Aucune réduction de règle appliquée.

## Allocation mécanique et limites

- Les [dessins Fab](fab.csv) donnent pour J2 un centre Z = −2,50 au lieu de 0 dans la coupe. Le dessin dépasse le bord gauche de 0,56 mm. Les pastilles restent sur la carte. Vérifier contacts, verrou et rayon de nappe avec le modèle réel. SW1 est centré à X = 40 au lieu de 46. SW2 et SW3 demandent deux actionneurs supplémentaires.
- J1 est centré à X = 45. Son dessin Fab finit à Z = −11,50, le volume RFQ à −14. Les références géométriques diffèrent de 2,50 mm. Vérifier la face de branchement, l’embout et le joint sur STEP. J3 vertical reste côté opposé au pack. Le passage du faisceau et la hauteur accouplée ne sont pas prouvés.
- Les surfaces utilisent les rectangles KiCad sans texte, les relevés H11/H12/H15 et les empreintes bibliothèque pour les nouveaux circuits. U4 utilise la largeur des pastilles et la projection jusqu’au bord supérieur, hors zone RF extérieure. Les deux faces totalisent 1 596 mm². Les rectangles peuvent se chevaucher ou inclure du vide. Leur somme n’autorise aucune conclusion sur le placement, le dégagement RF, les tests, les fixations, la thermique [H06](../06-aluminium/README.md) ou le routage.
- Quatre couches vérifiées sur P1E. Formats R/C contrôlés sur les empreintes sources. Nouveaux R/C budgétés en 0402. Ni seconde carte ni agrandissement du boîtier.

Les BOM d’étude n’incluent aucune provision arbitraire pour les circuits encore indéterminés de détection USB, sécurité thermique, défaut mémorisé, isolation DVP, surveillance de rails ou retour non visuel autonome. Ces fonctions restent exigées. La charge sur source par défaut reste une décision ouverte [H03](../03-courant/README.md). Rejouer les transitoires [H18](../18-sys/README.md) et les pertes d’alimentation [H17](../17-coupure/README.md) sur la variante intégrée avant toute capture. Aucun nouvel essai électrique ni mesure physique dans H19.

## Reproduction

Depuis ce dossier, avec KiCad 9.0.8 et ses bibliothèques, lancer `python3 bilan.py` puis `python3 contour.py`. Le second crée des copies temporaires, sans modifier P1E. Pour une nouvelle cotation, conserver le relevé daté, lancer sur une copie `python3 catalogue.py /chemin/vers/cache-vide` puis relancer le bilan. Les prix dépendent du jour de consultation.
