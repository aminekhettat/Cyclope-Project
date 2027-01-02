# H291 · Passage de CHGLED autour de D6

**Copie de travail, fabrication bloquée.** [Carte](Correction/Cyclope.kicad_pcb) · [Projet](Correction/Cyclope.kicad_pro) · [ERC](test-reports/ERC.json) · [Projet DRC](test-reports/Projet.json) · [JLCPCB](test-reports/JLCPCB.json) · [PCBWay](test-reports/PCBWay.json) · [Empreintes SHA-256](Empreintes.csv).

Cette révision repart de [H289](../289-anneaux/README.md). [H290](../290-c110/README.md) est rejetée. Les pastilles du TPD1E10B06DPYR respectent le dessin DPY0002A de [TI p.31](https://www.ti.com/lit/ds/symlink/tpd1e10b06.pdf#page=31), soit deux surfaces de 0,30 × 0,50 mm à entraxe 0,70 mm. Laisser passer CHGLED entre ces pastilles demandait 0,43 mm pour 0,40 mm disponible. D6 pivote de 90° et se déplace de (112,075 / 64,225) à (112,58 / 64,19) mm. CHGLED contourne désormais les deux bornes. La commande et le capteur TS restent sur leurs positions de H289. Aucun changement de schéma, composant, empreinte, diamètre ni nombre de vias. Le [premier essai](Premier.txt) avec déplacement de TS créait des conflits avec BAT. Il est écarté.

| Famille | Projet H227 → H291 | JLCPCB H227 → H291 | PCBWay H227 → H291 |
|---|---:|---:|---:|
| Largeurs | 29 → 0 | 0 | 0 |
| Isolements | 45 → 35 | 33 → 45 | 33 → 51 |
| Bord | 22 → 17 | 0 | 0 |
| Trou et cuivre | 0 | 0 | 49 → 25 |
| Entre trous | 0 | 0 | 84 → 66 |
| Diamètre | 0 | 199 → 105 | 0 |
| Couronne | 0 | 199 → 105 | 199 → 199 |
| Encre sur pastille | 0 | 199 → 0 | 199 → 0 |
| Hauteur et épaisseur | 0 | 336 → 0 | 168 → 0 |
| Total | 96 → 52 | 966 → 255 | 732 → 341 |

Les décomptes de 199 sont plafonnés. 207 vias restent sous 0,15 mm de couronne pour PCBWay. Zéro ERC, zéro connexion ouverte et zéro divergence sur les trois profils. La zone In1 reste dédiée à la masse. Le garde-fou de fabrication reste actif.

## Risque de retour de décharge

La liaison directe de D6 au via GND proche de SCK mesurait environ 2,10 mm en suivant les pistes. La nouvelle géométrie atteint environ 3,60 mm via la pastille de SW1. La piste directe entre le bouton et D6 est plus courte mais le retour ESD s’allonge. [Le balayage](Passage.txt) n’a trouvé aucun autre perçage libre dans le rectangle testé. Le composant reste présent et raccordé. La réduction des conflits ne vaut pas validation IEC. Rechercher un retour plus court et vérifier le couplage vers SCK avant sélection définitive.

Depuis ce dossier, utiliser `bash essai.sh` puis `bash final.sh` sur copie de travail sans ancien manifeste. [Liste détaillée](ecarts.txt) et [suivi CPU](ChargeCPU.csv).
