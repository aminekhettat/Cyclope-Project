# H320 · Témoin USB, hors filiation de la cible

[Carte](Correction/Cyclope.kicad_pcb) · [Rapports](test-reports/) · [Recoupement des capacités JLCPCB](Fabricabilite.md) · [Empreintes](Empreintes.csv).

Le déplacement de USB_DM et des branches voisines conserve les résultats H319 sur ERC, DRC projet, ouvertures et parité (tous à zéro) et JLCPCB (19 diamètres et 19 anneaux). Le contrôle PCBWay passe de 126 à 124 écarts, dont 29 distances entre trous.

Le [contrôle de recouvrement](Recouvrements.txt) échoue sur une identité de piste Q2. Le découpage du segment 420b80a8 a transféré sa première partie à 56c274b5. En F.Cu, le départ reste (105,446018 ; 75,582239) mm à 0,113 mm du centre du via de rayon 0,25 mm. La nouvelle portion de largeur 0,13 mm rejoint le segment initial en (103,800000 ; 77,228257) mm. La continuité physique à cette extrémité est conservée. Le résultat négatif du test par identifiant reste enregistré.

La priorité JLCPCB ne justifie pas ce détour. Repartir de H319 sans les changements USB de cet essai. Fabrication bloquée.
