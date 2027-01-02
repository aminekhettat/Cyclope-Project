# H324 · USB_DM devant le WROOM

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

Le premier essai H322 déplaçait R152 au-delà du contour d’assemblage de U301. Cette copie de H323 conserve les placements. Le via USB_DM passe à 0,45 mm en (90,376 mm, 79,395 mm). La piste USB_DP contourne ce via par le bas en B.Cu et VSYNC suit le même passage en In2.Cu. Le retour GND adjacent reste à 0,45 mm et se déplace en (90,945 mm, 79,197 mm). HREF dégage ce retour. Les largeurs de piste et les perçages sont inchangés.

Le couplage entre couches, la discontinuité de la paire USB et le retour vidéo restent à analyser sur l’empilage retenu. Le DRC nominal ne démontre ni l’impédance ni le respect des temps de propagation.

| Contrôle | H323 | H324 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 13 + 13 | 12 + 12 |
| PCBWay, anneau + trou à trou | 95 + 35 | 95 + 35 |

**Fabrication bloquée.** Douze vias restent hors profil cible.
