# Progression sur le même schéma H121

Chaque fichier résume le décompte par réseau de KiCad après remplissage. Les essais sont cumulatifs. Le changement de priorité modifie aussi les chemins des réseaux voisins.

| Essai | Modification | Connexions ouvertes | Vias | Coupures V33 |
|---|---|---:|---:|---:|
| H121 | Deux faces de signal | 120 | 210 | 0 |
| A | In2 partagé avec les signaux | 88 | 267 | 13 |
| B | Arbre 3,3 V prioritaire et échange U95/U97 | 89 | 253 | 0 |
| C | Permutation des passifs et points de test, pénalité de via accrue | 88 | 226 | 0 |
| D | Quatre passes de négociation puis routage strict | 80 | 213 | 0 |
| E | Alignement des trois TXU et de leurs condensateurs, une passe stricte | 78 | 205 | 0 |

E rapproche le bus sortant mais éloigne les capacités des interrupteurs caméra. Examiner C151 à C156, C481, C482 et C161 avant de retenir ce placement. Le tronçon DRV de 50 µm détecté pendant E est à reprendre.

| Essai | Modification | Connexions ouvertes | Vias | Coupures V33 |
|---|---|---:|---:|---:|
| F | Découplages caméra et commandes prioritaires | 67 | 235 | 1 |
| G | C8 et découplages logiques fixés, traitement correct du pochoir, tronc V33 à 0,18 mm dans le plan | 75 | 220 | 0 |

G est la copie de travail. Elle supprime aussi les quatre coupures GND communes aux essais précédents. Les 75 liaisons manquantes de G restent bloquantes.
