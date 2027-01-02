# H314 · Reprise de VSYS et ARM38

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

## Résultat de la reprise

Les [mesures des coudes](Coudes.csv) sur les extrémités communes de pistes montrent un té VSYS à 90°, 90° et 180°. La branche ARM38 rejoint le tronc par 0,15 mm de piste horizontale. Les angles mesurés sont 90°, 90,902° et 179,098° à la dérivation puis 135° au coude. Aucun angle aigu supplémentaire ne ressort de cette comparaison avec H313. Les deux anciennes paires de segments ARM38 ont été remplacées par trois nouvelles paires.

## Évolution des contrôles

| Indicateur | H227 | H300 | H312 | H313 | H314 |
|---|---:|---:|---:|---:|---:|
| ERC, liaisons ouvertes, parité | 0 | 0 | 0 | 0 | 0 |
| DRC projet, largeur / isolement / bord | 29 / 45 / 22 | 0 | 0 | 0 | 0 |
| JLCPCB | 966¹ | 114 | 52 | 48 | 48 |
| PCBWay | 732¹ | 204 | 132 | 128 | 128 |
| Vias Ø 0,40 / 0,45 / 0,50 mm | 318 / 0 / 0 | 50 / 81 / 187 | 26 / 73 / 219 | 24 / 72 / 222 | 24 / 72 / 222 |

¹ Certaines familles du rapport initial sont plafonnées. Les nombres sont les signalements produits par KiCad sur chaque profil et ne doivent pas être additionnés entre fabricants.

Les 24 vias de 0,40 mm déclenchent chacun une erreur de diamètre et une erreur d’anneau chez JLCPCB. PCBWay signale 96 anneaux et 32 espacements de trous. Les perçages de 0,20 mm et les règles de contrôle sont inchangés. [Obstacles à l’élargissement](Voisins.csv) et [axes](Axes.csv) permettent de retrouver les coordonnées.

Les [880 contacts géométriques](Recouvrements.txt) et les [64 passages locaux](PassagesApres.csv) subsistent. La [surface des plans](Plans.csv) reste inchangée face à H313. Les [166 références et affectations de pastilles](Comparaison.txt) sont conservées face à H227. L’ERC et les DRC ne valident ni la marge thermique, ni les transitoires, ni les tolérances de fabrication.
