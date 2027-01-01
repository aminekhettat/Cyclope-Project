# H199 · Recherche de vias supprimables sur la copie H198

**Conserver provisoirement les 318 vias.** Le [criblage](passages.py) trouve deux possibilités de contournement qui concernent le même via CLR2_N déjà étudié. Aucun autre passage dans les fenêtres testées. Ce résultat ne démontre pas un minimum global.

## Élargissement de la recherche H162

Le [tableau](Passages.csv) contient 335 essais orientés sur des chaînes de pistes délimitées par deux vias. En plus des centres des vias, on examine les points jusqu’au premier coude extérieur en l’absence de bifurcation. La recherche prend la plus petite largeur du trajet avec un plancher de 0,13 mm. Elle considère une distance de 0,153 mm aux obstacles, un retrait au bord de 0,50 mm et une fenêtre débordant de 3 mm autour des deux extrémités. Le plan de référence devra être contrôlé après toute modification. Les réseaux GND, V33, BAT, VSYS, VBUS, USB5, LX1, LX2 et les paires USB sont exclus de ce criblage pour ne pas diminuer leurs sections ni modifier leur fonction.

Aucun segment direct. Les deux corridors possibles partent de (125,20 et 76,55) mm ou du coude voisin (125,60 et 76,15) mm et visent le même via en (122,55 et 77,10) mm. Le premier itinéraire routé en [H162](../162-vias/README.md) avait augmenté de 6,381 mm la longueur de CLR2_N et de 8,427 mm le trajet hors référence en dehors des vias. Le second départ ne démontre aucune amélioration de ce point. Aucune suppression retenue.

## Condensateur C18

La [liste des pastilles](Points.csv) situe J2.15 à (88,40 et 71,00) mm et C18.1 à (90,22 et 74,95) mm sur B.Cu. Le trajet DVDD se ramifie au via (92,05 et 71,75) mm, qui connecte trois couches. Cette bifurcation sort du domaine du premier algorithme. Le [second calcul](Condensateur.csv) recherche une liaison au dos évitant le détour en face avant et le via de retour à (93,65 et 75,10) mm. Il teste cinq départs, cinq arrivées sur les pistes existantes et trois largeurs de 0,13 à 0,24 mm. Aucun des 75 essais ne relie les extrémités sans obstacle. Déplacer C18 ou les pistes voisines demanderait une nouvelle vérification du découplage et des retours.

Ce calcul ne change ni le PCB ni les profils DRC. Il reprend les pistes de [H198](../198-coeur/README.md). Exécuter depuis ce dossier sous jetable.py à priorité basse avec `python3 cpu.py passage python3 passages.py`. [AMDEC](AMDEC.csv) et [journal CPU](ChargeCPU.csv).
