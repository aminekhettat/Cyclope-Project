# H244 · Contours de sérigraphie sur copie de H227

**Conserver la correction pour la prochaine intégration.** La [copie KiCad complète](Contours/Cyclope.kicad_pro) retire 295 couples encre–pastille sur 471, soit 62,6 %. Les 176 couples restants correspondent exactement aux deux rapports Druid par identifiants. H227 reste intacte, aucun routage modifié. La fabrication reste bloquée.

| Contrôle | H227 | H244 |
|---|---:|---:|
| Couples géométriques sous 0,15 mm, dessins | 362 | 67 |
| Couples géométriques sous 0,15 mm, textes | 109 | 109 |
| Couples signalés par chacun des deux profils | 199 plafonnés | 176 |
| DRC projet | 96 | 96 |
| Druid JLCPCB / PCBWay | 966 / 732 | 943 / 709 |
| ERC / connexions ouvertes / écarts de parité | 0 / 0 / 0 | 0 / 0 / 0 |
| Empreintes / vias / textes visibles | 166 / 318 / 168 | 166 / 318 / 168 |

Le nombre natif de signalements baisse de 23 par profil car le compteur initial s’arrêtait à 199. Les autres diagnostics ont été comparés par catégorie, sévérité, description et identifiants. Aucune différence. Les alertes de diamètre et de couronne restent plafonnées. Voir [H243](../243-plafonds/README.md).

## Ce qui change

Trois empreintes de la bibliothèque locale Cyclope remplacent les références de bibliothèque de 47 résistances 0402, 25 condensateurs 0402 et sept points de test. Les deux traits de chaque résistance mesurent 0,16 mm entre centres. Ceux des condensateurs mesurent 0,12 mm et s’éloignent de 0,03 mm de l’axe médian. Le rayon des sept cercles passe de 0,70 à 0,72 mm. L’épaisseur reste de 0,12 mm. Tous les textes et détrompeurs sont conservés. [Affectations définitives](Affectations.csv). Les trois modèles adaptés proviennent des bibliothèques KiCad Community 2026, [licence et exception](Licence-KiCad.txt). Les seules adaptations portent sur le nom et les contours d’encre.

Les [196 objets examinés](Modifications.csv) comprennent aussi les propositions du premier passage. Celui-ci corrigeait 162 objets individuellement et laissait 154 couples, mais les [rapports du pilote rejeté](test-reports/Diagnostic/Profils.csv) indiquent 90 divergences de bibliothèque. La sélection finale garde uniquement les corrections symétriques reproductibles, soit 144 segments et sept cercles. Onze condensateurs et 23 points de test restent dans leur état initial. Reprendre les [176 écarts](Restes.csv) lors du dimensionnement définitif des textes, avec vérification de lisibilité, de séparation des encres, de pose et de résistance aux tolérances du masque. Aucun effacement de référence.

## Preuves et reproduction

Le [contrôle de géométrie](verifier.py) compare le contenu de la carte en neutralisant uniquement les noms de bibliothèque adaptés et les coordonnées des contours retenus. Les schémas sont également comparés après restitution des noms initiaux. Le nouveau remplissage sous le même projet donne une [différence symétrique nulle](Zones.csv) pour les deux zones. Le premier contrôle par représentation textuelle des zones a échoué. Le contrôle final compare leurs surfaces géométriques sous le même environnement de projet. Le premier rapprochement de la sélection définitive avec le tableau du pilote a été rejeté à cause des 22 paires conservées. Le relevé a été régénéré sur la copie finale avant le contrôle des [trois profils](test-reports/Contours/Profils.csv) et de [l’ERC](test-reports/Contours/ERC.json).

Depuis ce répertoire dans une copie de travail, utiliser `bash suite.sh` sous jetable.py à priorité basse avec KiCad 9.0.8, les bibliothèques de la machine, Druid 1.2.0 et les dépendances H232. La suite reconstruit le dossier Contours à partir de H227. Les diagnostics du premier passage restent archivés à part. [Journal CPU](ChargeCPU.csv). Le schéma électrique et les charges restant identiques, les limites électriques H227 s’appliquent sans gain revendiqué.
