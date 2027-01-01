# Hypothèses de fabrication pour H156

Les valeurs ci-dessous servent à calculer les pertes en continu. Elles ne constituent ni un empilage commandé ni une garantie de production. Les capacités publiées ont été consultées au début de la revue.

| Paramètre | [JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) | [PCBWay](https://www.pcbway.com/capabilities.html) | Décision |
|---|---|---|---|
| Cuivre externe | Multicouche fini à 1 ou 2 oz | La fiche générale indique 35 µm pour 1 oz. Les règles détaillées distinguent la feuille avant compensation | Calcul nominal à 35 µm finis. Ne pas ajouter la métallisation une seconde fois |
| Cuivre interne | 0,5 oz par défaut, options 1 et 2 oz | Le tableau standard commence à 1 oz, le tableau avancé mentionne la base 0,5 oz | 18 µm pour le cas JLCPCB. Confirmer l’offre PCBWay à cette épaisseur ou recalculer à 35 µm avec ses jeux |
| Trou métallisé | Moyenne annoncée de 18 µm | Plage de 18 à 25 µm au tableau avancé | Modèle à 18 µm. Demander le minimum local en coupe |
| Via de signal | Trou de 0,20 mm préféré. Différence de diamètre préférée de 0,15 mm | Anneau générique de 0,15 mm. Tableau avancé à 5 mil ou 4 mil selon classe | Ø 0,20 / 0,40 mm, anneau nominal de 0,10 mm. Acceptable au critère de diamètre JLCPCB. Inférieur de 1,6 µm à 4 mil, donc pas de validation PCBWay |
| Trou fini | Tolérance PTH de −0,08 à +0,13 mm, position ±0,075 mm | PTH ±0,08 mm | Distinguer outil et trou fini du via. Ne pas transposer automatiquement les valeurs des trous de composant |
| Pistes et espacements | 0,09 mm au tableau multicouche 1 oz. Largeur fabriquée ±20 % | Tableau général à 4 mil. Externe avant compensation à 18 µm, classe 4/5 mil et options plus fines. À 35 µm la classe de base est 5/6 mil | Les 12 écarts In2 interdisent de conclure à 4 mil. Viser 0,11 mm au moins. Confirmer la règle par face et par couche |
| Fraisage | 0,20 mm minimum et tolérance normale ±0,20 mm. Rainurage à 0,40 mm | 0,25 mm en fraisage standard, option avancée 0,20 mm | Retrait actuel 0,25 mm. Marge nominale 0,05 mm chez JLCPCB et nulle en standard PCBWay. Viser 0,30 mm, interdire le rainurage sur ces bords |

Avant de retenir une variante, demander les coupes d’empilage 1 mm, le cuivre de départ et fini sur chaque face, la compensation de gravure, les tolérances locales sur les étranglements et les perçages de via après dépôt. L’épaisseur de départ des faces externes ne se déduit pas de la moyenne de dépôt dans les trous. Les écarts de largeur après gravure et la tolérance de détourage ne sont pas des autorisations de réduire les jeux CAO.
