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
