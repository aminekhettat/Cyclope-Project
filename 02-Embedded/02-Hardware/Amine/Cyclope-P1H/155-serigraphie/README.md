# Cyclope GEN3 · H155 · Sauvegarde avant pause

La référence de routage complet est [H154](../154-chgled/README.md), commit a03c18a. H155 est une copie de travail pour la sérigraphie. Ne pas fabriquer ni alimenter.

Le [PCB](KiCad/Cyclope.kicad_pcb) porte les mentions CYCLOPE GEN3 H155 et BLIND SYSTEMS au dos. [Repères](Reperes.csv) après réaffectation des textes par marquer.py sur la base de H154. Le [DRC expérimental](essai/drc.rpt) donne zéro violation, zéro ouverture et zéro écart de parité. Le contrôle aux règles initiales et la comparaison du cuivre avec H154 restent à faire sur cette copie. H154 comptait 108 écarts aux règles initiales.

Reprendre en comparant les Gerber hors sérigraphie et les perçages avec H154, puis vérifier les deux faces exportées et adapter le plan interactif aux mentions supplémentaires. Les recouvrements possibles diminuent de 34 à 20, mais 53 repères dépassent 4 mm contre 39 auparavant. R113 atteint 14,992 mm. Revoir cette régression avant sélection. Logo encore à étudier selon la place restante. Les rapports et scripts H154 éventuellement présents localement en copie ne qualifient pas H155.
