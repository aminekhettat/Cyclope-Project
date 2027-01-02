# H271 · Banc à commutation avec retour U4 vers U3 corrigé

**Les chiffres issus du témoin Direct et des essais DirectV1, DirectC22 et DirectV2 ne qualifient pas la liaison réelle.** Le [calcul H246](../246-v33/deuxports.py) retranche le courant du port buck lors de la constitution de la boucle. Or le [port radio de la matrice GND](../232-courant/J-GND-0.14-Z.csv) va déjà des pastilles 1, 40 et 41 de U4 à la pastille 8 de U3. Le chemin buck va de U3 à U1 et intervient pour le courant d’entrée. Ajouter sa contribution dans la résistance propre de sortie compte un trajet supplémentaire. Le courant de la branche d’entrée et son couplage ne sont pas nuls pour autant.

## Impact sur H227 à 70 °C

| Cuivre | Aller | Retour | Ancien total | Total corrigé | Chute à 355 mA | Surestimation de la perte à 355 mA |
|---|---:|---:|---:|---:|---:|---:|
| J | 97,760 mΩ | 17,002 mΩ | 176,040 mΩ | 114,762 mΩ | 40,740 mV | 7,723 mW |
| P | 54,336 mΩ | 15,077 mΩ | 126,681 mΩ | 69,413 mΩ | 24,642 mV | 7,217 mW |

La variation de 21,754 mV en J et 20,330 mV en P est un écart de calcul à courant imposé. Le changement de tension dynamique au module doit être simulé. Le [tableau](Trajets.csv) comprend aussi le repos radio à 95 mA. Les références J et P reprennent les hypothèses de cuivre de H232 et ne représentent pas un engagement industriel.

## Traçabilité

1. [H270](../270-retour/README.md) calcule la boucle à partir des diagonales de la matrice des impédances. Le [générateur](banc.py) recoupe les résistances par la somme des pertes Joule des feuilles et tubes à un ampère, issue de la même extraction. Il vérifie l’égalité à 0,00001 mΩ près, les quatre couples de bornes et l’unicité de la ligne modifiée.
2. Les copies [H227](RetourH227.cir), [V1](RetourV1.cir), [C22](RetourC22.cir) et [V2](RetourV2.cir) utilisent le cuivre J. Les courants, inductances, ESR, biais et réglages du solveur demeurent identiques aux témoins. Les matrices V33 sont communes, les retours utilisent la carte correspondante. Le déplacement C7/C18 ne change pratiquement pas la résistance de cette branche.
3. Le banc réduit ne représente pas les inductances locales des banques ni la matrice de couplage entre entrée et sortie. Le [pilote complet](../248-commutation/README.md) reste en échec. Aucun résultat de phase, de CEM rayonnée ou de stabilité de série ne peut en être déduit. Vérifier la tension différentielle et le courant simultanément aux bornes de U3 et aux bornes du module.
4. Les essais H250 et H256 restent les témoins historiques à résistance majorée. Les courants, PG, spectres et bilans énergétiques qui en dépendent gardent cette hypothèse, y compris H254, H255, H257, H259, H265 et H266. Les nouvelles mesures doivent être confrontées à chacune des conclusions concernées avant tout choix.

Sous environnement jetable à basse priorité, exécuter `python3 cpu.py banc python3 banc.py` puis `python3 lancer.py RetourH227`. Le lanceur contrôle le modèle TI, surveille le CPU et vérifie le journal final et ses douze mesures. L’archivage du binaire en cache local conserve son empreinte et celle du circuit. Attendre la qualification du témoin corrigé avant les trois comparaisons corrigées.

## Contrôle en cours de rampe

Sur [les fenêtres closes](Fenetres.csv) entre 310 et 340 µs, la sortie culmine à 0,82531 V pour RetourH227 contre 0,82647 V pour Direct. Les maxima de L1 valent respectivement 1,9293 et 1,9271 A, les minima de VIN 3,19706 et 3,19699 V. DirectV1 est également présent et conserve la résistance majorée. Les traces courtes ne couvrent pas encore PG ni l’échelon radio. Aucune conclusion de stabilité.

[fenetres.py](fenetres.py) lit uniquement les intervalles terminés, interpole aux extrémités, change le signe de I(Vsys) pour compter positivement le courant fourni et associe chaque valeur à l’empreinte du circuit. La référence Direct est l’archive de H250. Pour une relecture, passer à `python3 lecture.py fenetres python3 fenetres.py` les chemins des binaires RetourH227.raw et DirectV1.raw, avec leur circuit homonyme à côté. Une trace complète ajoutera des fenêtres et peut modifier les arrondis si les données ont été recompressées. Le [journal de lecture](ChargeLecture.csv) est indépendant des journaux de calcul.

### Palier de courant avant PG

L’intervalle clos de 360 à 390 µs donne les valeurs suivantes. Les extrema sont calculés séparément et peuvent survenir à des instants différents.

| Banc | VIN min | Sortie max | Radio max | Crête L1 | Crête source |
|---|---:|---:|---:|---:|---:|
| Direct | 3,0231 V | 2,8440 V | 2,8192 V | 2,5061 A | 1,5212 A |
| RetourH227 | 3,0220 V | 2,8441 V | 2,8281 V | 2,5100 A | 1,5262 A |
| DirectV1 | 3,0241 V | 2,8445 V | 2,8193 V | 2,5066 A | 1,5201 A |

Le retour corrigé augmente le maximum radio de 8,86 mV sur cette fenêtre et le pic de courant de la bobine de 3,88 mA par rapport à Direct. Le courant de source simulé est celui du banc SYS. La batterie et le power path ne sont pas modélisés ici. PG reste sous 0,66 mV pendant cet intervalle. Conserver le reset actif. Les échelons après PG et les mesures de fin restent à vérifier.

### Sortie à 410 µs et premier appel du témoin V1

Entre 390 et 410 µs, RetourH227 atteint 3,3748 V en sortie de U3 et 3,3600 V au WROOM. PG reste sous 0,78 mV. Le franchissement de 3,15 V ne suffit donc pas à établir la disponibilité du système. [H279](../279-dynamique/README.md) distingue les tensions du superviseur et du WROOM pendant cette montée.

Entre 550 et 600 µs, le minimum radio de DirectV1 est de 3,229538 V, celui de Direct de 3,229534 V. L’écart de 4 µV ne justifie aucune préférence de placement. Ces deux témoins conservent la résistance de liaison surestimée. Attendre les cas corrigés et les phases radio suivantes avant le classement.

### Palier avant connexion des charges

La [lecture H279](../279-dynamique/Franchissements.csv) donne 440,971 µs pour PG à 2 V sur RetourH227. De 410 à 450 µs, la sortie culmine à 3,44121 V et la liaison radio à 3,43755 V. Les deux tensions dépassent nominalement 3,3 V à vide. Le modèle n’inclut pas les charges réelles de veille. Conserver les réserves sur le mode basse consommation.

### Première montée de courant de 550 à 600 µs

RetourH227 donne 3,23376 V au minimum sur U4 contre 3,22953 V sur Direct. Le calcul du retour de masse corrige donc ce minimum de 4,23 mV pour la rampe imposée jusqu’à 95 mA radio. La tension de sortie minimale de U3 vaut 3,24176 V sur les deux bancs. La [reconstruction de courant H279](../279-dynamique/Liaison.csv) inclut aussi le début de la transition suivante à 355 mA.
