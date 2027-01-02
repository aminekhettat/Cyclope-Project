# H321 · AL1 et AL2 sous l’AXP2101

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et profils vérifiés](Empreintes.csv) · [Capacités JLCPCB](../320-usb/Fabricabilite.md).

La copie repart de H319. Les deux vias passent à 0,45 mm, perçage maintenu à 0,20 mm et anneau nominal de 0,125 mm. La branche VSYS se décale de 40 µm et conserve ses largeurs. Les deux tentatives antérieures ont échoué sur les distances cuivre et les contours d’assemblage. Le déplacement final de D3 de 40 µm vers J1 et de D5 de 180 µm vers la droite dégage les retours GND. L’écart entre les contours d’assemblage de D3 et J1 reste de 15 µm, les tolérances physiques de montage et l’accès restent à vérifier.

| Contrôle | H319 | H321 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 19 + 19 | 17 + 17 |
| PCBWay, anneau + trou à trou | 95 + 31 | 95 + 31 |

**Fabrication bloquée.** Les 34 écarts du profil cible correspondent à 17 vias. La conformité électrique des rails et l’efficacité des protections nécessitent encore une vérification sur la géométrie finale.
