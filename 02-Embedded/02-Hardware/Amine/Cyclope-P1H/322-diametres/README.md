# H322 · Trois vias agrandis sans déplacement des composants

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

L’optimisation linéaire en nombres mixtes sur H321 déplace les axes et conserve les largeurs de piste, les perçages de 0,20 mm et les diamètres déjà atteints. Son optimalité se limite aux déplacements et aux contraintes représentés. Le premier essai agrandissait quatre vias mais introduisait un chevauchement entre R152 et U301. L’[essai écarté](essai1/ecarts.txt) est conservé. Le second impose l’abscisse de R152 et abandonne la recherche de gains sur les distances entre trous hors cible.

Les trois vias agrandis sont HREF, GND à proximité de USB_DM et VSYS. Le résultat compte 223 vias de 0,50 mm, 81 de 0,45 mm et 14 de 0,40 mm. Aucun changement de composant ni de direction d’axe demandé par le solveur. Les chemins PCLK, HREF, VSYNC et USB modifiés doivent être inclus dans la vérification électrique finale.

| Contrôle | H321 | H322 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 17 + 17 | 14 + 14 |
| PCBWay, anneau + trou à trou | 95 + 31 | 95 + 34 |

**Fabrication bloquée.** PCBWay présente trois écarts de distance supplémentaires. Conserver H321 comme référence de comparaison et contrôler les retours sur la cible JLCPCB avant de conclure.
