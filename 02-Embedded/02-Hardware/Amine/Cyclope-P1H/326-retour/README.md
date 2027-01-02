# H326 · Retour de C26 et passage de la sonde

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

Sur H325, le via de masse près de C26 est pris entre DOVDD, VRTC et TS. Le passage à 0,45 mm impose de décaler TS, BAT, le via VBUS et le coude de CC2. Le [premier essai](essai1/ecarts.txt) laisse sept conflits cuivre. Le décalage du départ de TS de 40 µm et du coude de CC2 de 50 µm rétablit les distances projet. Les sections BAT conservent leurs largeurs.

**Point de vigilance d’assemblage.** Le centre du via VBUS est à 65,543 mm sur Y et la pastille U1.37 commence à 65,775 mm. Avec un rayon cuivre de 0,225 mm, l’écart nominal est de 7 µm. Les deux éléments sont reliés sur le même réseau par la piste. Le bord du trou de 0,20 mm est à 132 µm de la pastille avant tolérances, contre 178 µm auparavant. Vérifier la couverture du via, l’ouverture du masque et le risque d’aspiration de brasure en intégrant les tolérances de positionnement et de perçage. Ne pas traiter les 7 µm comme une bande de masque disponible.

La carte demande la couverture des vias sur les deux faces avec une extension nominale de masque nulle. Aucune exception locale n’est inscrite pour le via VBUS 2282fd0b. En retranchant seulement 75 µm de décentrage de perçage aux 132 µm, il reste 57 µm avant variation de diamètre et de position du masque. Cette valeur partielle ne constitue pas un jeu garanti. Voir le [recoupement JLCPCB](../320-usb/Fabricabilite.md).

| Contrôle | H325 | H326 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 11 + 11 | 10 + 10 |
| PCBWay, anneau + trou à trou | 95 + 35 | 95 + 35 |

**Fabrication bloquée.** Contrôler particulièrement la pastille U1.37 et les sections de BAT sur la révision retenue.
