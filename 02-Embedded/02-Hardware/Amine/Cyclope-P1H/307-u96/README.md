# H307 · RESETB sous U96

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Contrôles KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

**Fabrication bloquée.** ERC, DRC projet, ouvertures et parité restent à zéro. JLCPCB passe de 64 à 62 écarts et PCBWay reste à 137.

Le via RESETB passe de 0,40 à 0,45 mm par centrage entre les coins arrondis des pastilles de U96. Le trou reste à 0,20 mm. La piste A_D6 se décale de 60 µm sur In2. Le [premier essai](essai1/ecarts.txt) réduisait le jeu à 134,3 µm. La reprise du coude à 45° supprime cette erreur. Les coins des pastilles de 0,20 mm de large et rayon 0,05 mm ne laissent qu’environ 2 µm de réserve au-delà de 0,15 mm, à vérifier sur le procédé retenu.

[Ouvertures.csv](Ouvertures.csv) répertorie les centres de vias candidats sur la base H306 à pistes fixes. Le calcul de proximité ne valide ni les raccordements ni les tolérances. Toute proposition doit être vérifiée sur copie après remplissage des zones.
