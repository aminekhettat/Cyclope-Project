# F2, F6 et F7 · Peut-on intégrer les fonctions étudiées ?

**Hypothèse de travail** — monobloc à trois cartes, calcul et puissance, commande tactile supérieure, verrou latéral indépendant. La carte principale complète reste à concevoir. L’illustration garde le témoin du lot 16 pour les volumes de la carte principale. Ne pas raccorder les bancs tels quels.

![Encombrement de la platine de verrouillage](lateral.png)

[Maquette Blender](Cyclope-Lateral.blend) · [Verrou routé](KiCad/Protege.kicad_pro) · [Schéma](Verrou.pdf) · [Réception EN](Rappel.pdf) · [Inventaire d’étude](achats-etude.csv)

## Surface et implantation

Les contours de dégagement KiCad du lot 16 sont découpés à la limite du PCB, puis réunis par face. Le total de 1 070 mm² représente 65,1 % des 1 643 mm² utilisables en projection. Le module ESP32-S3 est inchangé. Le scénario de remplacement enlève les éléments identifiés dans [la comparaison](composants.csv). Il garde R21/R22 et les points d’essai, et compte les empreintes des bancs en dehors des connecteurs de laboratoire. L’intégration directe des lots 09, 11 interne, 12, 14V et 17 occuperait 90,9 %. Déporter le verrou et ajouter R41/C41 à la réception ramène ce chiffre à 78,5 %. Le faisceau, le séquenceur, les protections complémentaires, les réserves mécaniques et les couloirs de routage restent à intégrer. La somme ne démontre pas la faisabilité.

Le [verrou](drc.rpt) occupe 41 × 20 × 0,8 mm contre 48 × 43 mm au lot 13. Après plusieurs échecs du routeur sur deux couches, le routage quatre couches emploie In1 pour la masse, In2 pour AON et 59 vias de 0,5/0,3 mm. Pistes et espacements minimaux configurés à 0,16 mm. Vérifier la disponibilité de cet empilage et des perçages [auprès de JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/). Les contrôles ERC, DRC, parité et continuité passent. Les deux récepteurs comparés ont chacun leur schéma et leur ERC, sans routage. J1 est un faisceau soudé de six fils. Son brochage diffère de la carte de boutons. Ne pas les associer directement.

Le modèle projette les encombrements des 37 empreintes. Les hauteurs de 0,65 à 1,45 mm sont provisionnelles. Il reste 0,40 mm vers la paroi interne et 0,60 mm au droit de la protection du pack. Aucun croisement de surfaces identifié entre la nouvelle carte équipée et les autres sous-ensembles à ces cotes. Il manque la fixation, le diélectrique arrière, les fils, les rayons de pliage, le gonflement admissible du pack et les tolérances. Ne jamais utiliser la cellule comme appui. Revalider antenne, inertie, thermique et vibrations. La CAO ne vaut pas validation d’étanchéité.

## Pourquoi conserver un rappel à la réception ?

Le [modèle de liaison](liaison18.cir) place 0,3 Ω et 150 nH entre le verrou et EN. Le front de 5,25 V dure 20 ns. Les seuils de travail viennent du lot 13. Sur 120 cas, les maxima OFF des six combinaisons par défaut sont les suivants.

|Défaut indépendant|Récepteur nu|Avec 5,1 kΩ et 10 nF local, 6 nF effectifs|
|---|---:|---:|
|Liaison intacte|1,340 V|0,080 V|
|Fil EN ouvert|7,100 V|0,256 V|
|Commande haute impédance|1,334 V|0,131 V|
|Masse décalée de 250 mV|1,575 V|0,292 V|
|Fuite 1 kΩ|2,506 V|2,282 V|

Les valeurs extrêmes sur fil ouvert proviennent du modèle flottant sans diodes internes. Tout franchissement de 0,4 V retire la garantie d’arrêt. Il ne prouve pas un démarrage effectif. En commande active intacte, le plateau final minimal reste à 1,802 V avec les deux rappels. Le test doit être étendu aux coupures de masse, aux fuites combinées, aux décharges, aux signaux transitoires de SYS et à la perte de MR_N. Une infiltration résistive impose toujours une barrière mécanique et un arrêt indépendant.

## Rejouer

Depuis ce dossier, utiliser Python avec pcbnew 9, NumPy et Shapely. Exécuter python3 emprise.py, python3 schema.py, python3 reception.py, bash verifier.sh puis python3 extraire.py. Lancer LTspice sur liaison18.cir puis python3 analyse.py. Générer la maquette avec la commande ci-dessous.

```sh
blender -b ../14-commandes/Cyclope-Commandes.blend -t 3 --python-exit-code 1 -P lateral.py -P ../07-usb/contacts.py -P limites.py
```

Le regroupement de 168 positions sous 52 références catalogue ne constitue pas un fichier de commande. Les préfixes 14T et 14V identifient les touches et le verrou. Les pièces sans achat, les points de test, le pack, le capteur et les liaisons sont hors quantités.
