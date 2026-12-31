# 91 · Limiter la tension sur la commande du fusible électronique

**Décision de revue — réserver cette carte à la comparaison sur banc.** Sur 48 insertions simulées à 20 V, le pic sur EN/UVLO descend de 7,83 à 5,57 V. Une contamination équivalente à 1 MΩ vers USB5 suffit toutefois à dépasser 6,5 V en régime permanent. Aucun changement de la définition de référence du [lot 90](../90-fronts/README.md).

## Comprendre le montage

Suivre la feuille F01 du [schéma](Principal.pdf). USB5 arrive sur U2.5. Le pont R4 et R16 divise la tension pour autoriser U2.1 quand la source est suffisante. Le pont indépendant R17 et R18 coupe en surtension par U2.2. Le verrou utilisateur se trouve sur [une carte distincte](Protege.pdf). Une protection correcte de U2 ne prouve donc pas le maintien du produit à l'arrêt.

|Élément|90|91|Rôle|
|---|---|---|---|
|R4|24,9 kΩ 0,1 %|390 kΩ 1 % C25782|Limiter le courant vers EN selon la recommandation TI au-dessus de 5 V|
|R16|10 kΩ 0,1 %|150 kΩ 1 % C25755|Ajuster le seuil théorique de montée à 4,33 V pour 1,203 V|
|C43|absent|330 pF ±5 % C0G C237559|Filtrer une impulsion sur le point milieu|

À 5 V, le pont consomme 9,26 µA contre 143 µA. Sa résistance équivalente vaut 108,3 kΩ. Avec C43 seul, la constante de temps vaut 35,75 µs. Une fuite de 100 nA déplace donc le seuil de 10,8 mV au point milieu. Une résistance parasite vers USB5 modifie aussi le rapport du diviseur. La plage recommandée et la tenue absolue ont des usages différents. Pour EN, viser au plus 5 V en service et exclure tout dépassement de 6,5 V. Voir [TI TPS25947, §6.1 à 6.5](https://www.ti.com/lit/ds/symlink/tps25947.pdf). Au-delà de la plage recommandée, les fuites simulées sont des hypothèses.

## Lire les 592 essais LTspice

|Banc et données|Variable étudiée|Constat|
|---|---|---|
|[Insertion](insertion91.cir) · [288 lignes](insertion.csv)|Câble, temps de montée, condensateurs et parasites, avec fusible ouvert|À 20 V, la pente descendante excède 10 V/µs dans 3 cas sur 48 pour chaque version. Pic de 16,29 V/µs en valeur absolue. La pente dépend du modèle et du pas.|
|[Écrêtage](ecretage91.cir) · [144 lignes](ecretage.csv)|Plateaux imposés de 23 à 28,72 V, 8 à 100 µs, depuis trois niveaux|Au-dessus de 6,5 V sur EN dans 48/48 cas initiaux, 36/48 après changement des résistances et 20/48 avec C43. Un C43 ouvert annule le bénéfice du filtrage.|
|[Paliers](palier91.cir) · [160 lignes](palier.csv)|Tolérances opposées, courant ±100 nA, résistance vers masse ou source|À 4,75 V sous 1 GΩ, minimum 1,2895 V pour 1,223 V requis. À 4,5 V, minimum 1,2211 V. Sous 1 MΩ, minimum 1,1641 V à 4,75 V et maximum 7,0555 V à 20 V.|

La mesure monte est la durée cumulée sous le seuil. 979 µs indique une absence de franchissement dans la fenêtre. Les plateaux imposés explorent des limites, y compris au-delà des 28 V absolus d'entrée. Le modèle d'insertion simplifie U5 par une loi linéaire par morceaux. Il exclut la commutation interne de U2. Aucune conclusion de conformité IEC ESD ou de tenue réelle de la [TVS2200](https://www.ti.com/lit/ds/symlink/tvs2200.pdf). Voir aussi [retours de courant](../52-retours/README.md) et [protocole ESD](../02-esd/README.md).

## Implantation et vérification

Ouvrir [Principal](KiCad/Marge/Principal.kicad_pro) avec [Protege](KiCad/Protege.kicad_pro). R4 se déplace de 0,5 mm à gauche et de 0,085 mm vers le haut. Un via V33 se déplace de 0,198 mm sur sa diagonale. Le 0201 reste sur B.Cu entre R4 et R16. Le [calcul de distance](proximite.csv) donne 0,1268 mm de UV à USB5 hors zones. Les règles KiCad sont inchangées. Le [modèle Blender](Cyclope-Seuil.blend) vérifie les enveloppes nominales de R4 et C43, hors brasures, tolérances, dilatation et vibrations.

Les [trois références](catalogue.csv) étaient indiquées disponibles lors du relevé. Faire confirmer le procédé 0201, le remplissage des vias et l'assemblage double face par le fabricant. Les [209 positions](ensemble.csv) incluent les autres cartes. Le contrôle des [connexions](controle.txt) retrouve six fils identiques. ERC, DRC et parité passent sur les deux cartes.

Pour reproduire, depuis ce répertoire avec le lot 90 disponible, lancer python3 variante.py sur une copie de travail, puis les trois fichiers .cir dans LTspice 26.2.1. Conserver les journaux homonymes, puis lancer bash verifier.sh avec KiCad 9, Python pcbnew et Shapely, Blender 5. Consulter [bilan.txt](bilan.txt). Les modèles ne couvrent ni la protection interne de chaque broche, ni la dispersion complète des fronts.

**Critère de poursuite.** Sur coupon passif isolé, relever USB5, UV et OV par sondes haute impédance à faible capacité connue. Comparer à sec, sous résistance étalon et C43 absent. Vérifier le retour à 5,25 V et le démarrage à 4,75 V. Ne pas appliquer les niveaux hors limite à une carte équipée. Avant intégration, démontrer les marges sur entrée, commandes et U103, puis contrôler le verrou et l'absence de redémarrage avec charge fictive. IN16, IN17, IN18 et IN46 restent ouverts.
