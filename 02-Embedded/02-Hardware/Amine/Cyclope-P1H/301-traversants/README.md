# H301 · Isolement des pistes au voisinage des traversants

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

| Contrôle | H300 | H301 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB | 114 | 112 |
| PCBWay | 204 | 192 |
| Isolements communs | 14 | 12 |

Le solveur déplace les axes et conserve les largeurs et diamètres. Deux conflits sous J1 disparaissent sur USB_DM et PWROK. La branche USB_DM est décalée de 15,05 µm. Les longueurs cumulées sont de 39,954 mm sur DM et 39,751 mm sur DP. Vérifier l’impédance et le retour avant validation. Les [douze écarts communs](Traversants.txt) concernent BAT sous U4 et FB, V33, SDA et ESP_EN près de J1. Les profils comptent plusieurs défauts pour un même via.

Les [874 recouvrements initiaux](Contacts.csv) subsistent sur 875 recensés. Le minimum géométrique de 1,52 µm inclut des contacts périphériques du même net. Ce comptage ne garantit aucune section de conduction. In1 conserve une composante GND de 838,34 mm² sans piste. V33 sur In2 reste en deux parties pour 364,16 mm². Les [166 références et affectations de pastilles](Comparaison.txt) sont conservées face à H227.

Reproduction locale dans une copie vierge avec essai.sh puis final.sh. Le mode inventaire conserve les défauts fabricants et interdit la libération. Aucune modification des règles.
