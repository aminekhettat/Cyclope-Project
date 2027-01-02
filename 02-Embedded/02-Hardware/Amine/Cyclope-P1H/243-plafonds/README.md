# H243 · Dépassement des compteurs DRC

**Conserver H227.** Les rapports KiCad H238 signalent 199 paires de sérigraphie pour chacune des huit cartes dans chacun des deux profils. La mesure indépendante retrouve les 199 paires et en identifie **272 supplémentaires sur H227**. H237-B et D ajoutent deux couples. Les règles et les cartes restent intactes.

## Compteurs par profil

Les nombres de DRC ci-dessous sont les sorties natives de [H238](../238-druid/Profils.csv). Les autres colonnes sont des comptages géométriques, sur les mêmes fichiers contrôlés par empreinte. Les 96 écarts du projet initial restent à traiter séparément.

| Carte | DRC JLCPCB / PCBWay | Couronnes sous les seuils Druid J / P | Diamètres J sous 0,45 mm | Encre et pastille sous 0,15 mm |
|---|---:|---:|---:|---:|
| H227, H237-A et C, H238-C | 966 / 732 | 318 / 318 | 318 | 471 |
| H237-B et D | 966 / 732 | 318 / 318 | 318 | 473 |
| H238-A | 964 / 730 | 255 / 318 | 255 | 471 |
| H238-B | 964 / 730 | 312 / 312 | 312 | 471 |

Chaque via a un trou nominal de 0,20 mm et le même diamètre sur les quatre couches. Pour J, les deux alertes de diamètre et de couronne sur les vias de 0,40 mm relèvent des règles économiques Druid. Elles visent les mêmes objets. A les évite sur 63 vias. Pour P, B atteint 0,15 mm de couronne sur six vias. Les [cumuls indicatifs](Synthese.csv) remplacent les seules catégories plafonnées examinées. Ils additionnent des diagnostics de nature différente et ne constituent ni un nouveau résultat KiCad ni un nombre de pièces refusées. La distinction entre conditions industrielles et marges internes reste celle de [H230](../230-fabricabilite/README.md).

## Ordre de correction au gel

1. **Dessins des empreintes.** Les 362 paires sur H227 impliquent 196 objets de 113 empreintes. Toutes opposent un dessin à une pastille de son propre composant. Corriger d’abord les contours dans les empreintes locales sur copie en préservant les détrompeurs, les polarités, les repères de nappe et l’orientation. Le minimum géométrique est de 0,09988 mm sur C481.
2. **Repères.** Les 109 paires restantes concernent 73 textes, dont 77 couples avec un autre composant. Le point le plus serré est R38 face à C92.2 à 0,07323 mm. Employer la [liste par repère](ParRepere.csv) pour déplacer les textes et vérifier leur taille définitive. Conserver les références de tous les composants et points de test. La mesure porte sur l’encre actuelle avant agrandissement.
3. **Régression caméra.** Les [seules nouvelles paires](Ecarts.csv) de H237-B et D sont C19 face à C17.1 et C17.2, à 0,143661 et 0,143740 mm. Le relevé du plus proche voisin H238 identifiait déjà le premier. Aucune autre différence dans les identifiants des couples sous le seuil.

## Contrôle indépendant

[Mesures](Mesures.csv) et [groupes](Groupes.csv) distinguent les paires par identifiants KiCad. Le contrôle utilise les polygones extérieurs des ouvertures et de l’encre, sur la même face, avec erreur demandée de 0,1 µm. Les distances dans la bande 0,1500 ± 0,0003 mm sont isolées. Aucune paire ne tombe dans cette bande. Les 3 184 observations natives de sérigraphie sont retrouvées. Sur les dessins, les jeux recoupent les rapports à 0,3 µm près.

Le premier rapprochement supposait que chaque valeur DRC reproduisait le minimum géométrique global. Le test a échoué avec un écart maximal de 53,501 µm. Le [second calcul](Traits.csv) décompose chaque caractère en segments KiCad de largeur 0,12 mm et mesure le jeu minimal entre leur axe et la pastille, moins le demi-trait. Ces minima recoupent le calcul polygonal à moins de 0,196 µm. Sur 864 observations de texte, 368 valeurs natives diffèrent du minimum de plus de 0,3 µm. Dans 320 de ces cas, un autre trait donne une distance compatible. Pour C93 face à U95.7, U3 face à U3.5 et U151 face à U152.6, aucune distance individuelle ne suffit à expliquer la valeur native à cette précision. Les deux méthodes indépendantes et le DRC les placent tous sous la cible. Les écarts numériques restent ouverts. Le contrôle conserve le plus petit jeu géométrique pour l’étude.

Depuis ce dossier sous jetable.py à priorité basse et avec les dépendances H232, exécuter `python3 cpu.py serie python3 mesurer.py`, puis `python3 cpu.py segments python3 traits.py` et `python3 cpu.py confrontation python3 recouper.py`. Le premier essai avait appelé GetWidth sans préciser la couche. Le calcul conservé compare explicitement les quatre diamètres. [Journal CPU](ChargeCPU.csv). Aucun export fournisseur.
