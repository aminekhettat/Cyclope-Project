# Recoupement JLCPCB · H320 · 2 janvier 2027

Cible retenue par Amine pour BG_WORK. PCBWay reste un comparatif informatif. Le contrôle de libération historique reste verrouillé, sans modification des règles ou suppression de rapports.

La [fiche officielle JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) a été consultée le 2 janvier 2027. Le [fichier KiCad](Correction/Cyclope.kicad_pcb) définit quatre couches cuivre et une épaisseur de 1 mm. Les épaisseurs détaillées de diélectrique et de cuivre ne sont pas explicitement définies dans un bloc stackup. Le profil de travail suppose 1 oz en extérieur et 0,5 oz en intérieur. Ce sont des options publiées pour le multicouche. La référence de stratification exacte et les épaisseurs finies minimales restent à confirmer.

| Point contrôlé | Capacité publiée | H320 et décision |
|---|---|---|
| Via traversant | En multicouche, couple trou / diamètre minimal 0,15 / 0,25 mm. Trou préféré 0,20 mm. Différence de diamètres conseillée 0,15 mm. | Les 19 vias de 0,20 / 0,40 mm ont une différence de 0,20 mm. Cette géométrie dépasse le minimum publié. |
| Coût | Pour 0,20 mm de trou, un diamètre inférieur à 0,45 mm entraîne un supplément. | Le profil local Druid 1.2.0 produit 19 défauts de diamètre et 19 d’anneau sur ces mêmes vias. Les garder bloquants jusqu’à correction physique. L’intitulé local mentionne le test Kelvin. La fiche publique confirme le supplément, sans établir son mécanisme pour cette carte. |
| Anneau radial | La fiche distingue les vias et les trous métallisés de composants. | (0,40 − 0,20) / 2 = 0,10 mm. Viser 0,125 mm au minimum sur les vias concernés, soit 0,45 mm de diamètre. Conserver les règles distinctes des pastilles traversantes. |
| Espacement des trous | 0,20 mm entre vias et 0,45 mm entre trous de pastilles. | Aucun signalement de distance entre trous sous [JLCPCB](test-reports/JLCPCB.json). Vérifier séparément les paires mixtes. |
| Pistes | Multicouche 1 oz, 0,09 mm de largeur et d’isolement. Largeur finie annoncée à ±20 %. | Conserver 0,13 mm de largeur et 0,15 mm d’isolement projet. Au minimum nominal, la largeur peut descendre à 0,104 mm. Ne pas en déduire une garantie de courant. |
| Perçage et métallisation | Position ±0,075 mm. Métallisation moyenne 18 µm. | Une moyenne ne garantit aucun minimum local. Obtenir les limites du procédé pour la validation de courant et d’anneau résiduel. |

Les [empreintes de contrôle](Empreintes.csv) lient les rapports aux fichiers et aux profils locaux. Aucune commande, transmission ni dérogation. Les contrôles nominaux ne prouvent ni le comportement électrique ni la fiabilité en série.
