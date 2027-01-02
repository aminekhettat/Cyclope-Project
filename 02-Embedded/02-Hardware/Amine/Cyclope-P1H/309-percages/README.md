# H309 · Espacement des perçages

**Essai rejeté.** La base reste [H308](../308-centres/README.md). [Carte témoin](Correction/Cyclope.kicad_pcb) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

La modélisation conjointe des diamètres et des espacements n’a pas donné de solution exploitable [en 150 s](limite/Resultat.txt). À diamètre constant, la formulation [binaire](binaire/Resultat.txt) a signalé une impossibilité malgré un résidu initial inférieur à 10⁻¹² pour les inégalités. Ce diagnostic numérique ne prouve aucune impossibilité physique.

La formulation continue minimise les déficits projetés entre axes et autorise des déplacements bornés des passifs. Les [déficits](Marges.csv) changent, sans réduire les comptes KiCad. H308 et H309 affichent toutes deux zéro ERC, DRC projet, liaison ouverte et écart de parité. JLCPCB conserve 30 diamètres et 30 anneaux hors règle. PCBWay conserve 99 anneaux et 33 espacements hors règle. La fabrication reste bloquée.

La convergence demande désormais de modifier les tracés localement. Les faibles déplacements de cette copie ne sont pas repris.
