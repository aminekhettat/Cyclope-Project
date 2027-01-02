# H250 · Diagnostic du démarrage TPS63802

**Réserve H271.** Le banc utilise une liaison U3 vers U4 de 176,04 mΩ en J. La [correction du trajet de masse](../271-banc/README.md) donne 114,76 mΩ. Conserver ces résultats comme témoins historiques.

**Banc témoin, aucune modification du PCB.** Le [pilote H248](../248-commutation/README.md) révèle une excursion de VIN pendant le démarrage. L’expérience sépare les effets des inductances de découplage et de leurs couplages du reste du circuit. La source, la bobine, les résistances, les onze capacités avec ESR, le pont de réglage, le modèle TI, le trajet de liaison U3 vers le WROOM, les charges et les paramètres LTspice restent inchangés.

| Circuit | Inductances de découplage à l’entrée | Inductances de découplage à la sortie | Mutuelles conservées |
|---|---|---|---:|
| [Pilote H248](../248-commutation/U3H227.cir) | Oui | Oui | 39 |
| [Direct](Direct.cir) | Non | Non | 0 |
| [Entree](Entree.cir) | Oui | Non | 3 |
| [Sortie](Sortie.cir) | Non | Oui | 36 |

Direct a terminé les 800 µs. Le contraste à 310 µs motive les [deux essais courts H251](../251-amorcage/README.md) pour départager les réseaux. Le retrait des inductances représente un témoin mathématique. Il n’autorise ni la suppression des condensateurs ni l’acceptation d’une tension calculée sur la carte.

Sous jetable.py à priorité basse, python3 cpu.py banc python3 temoin.py reconstruit les circuits et contrôle leurs invariants. Utiliser python3 lancer.py Direct pour le témoin. Examiner le journal et les mesures de démarrage avant de comparer la réponse à la charge. L’absence de tension nominale invalide la comparaison des échelons dans ce modèle à charge limitée.

## Résultat intermédiaire de Direct au premier palier

Le [journal de démarrage extrait](../248-commutation/Direct-demarrage.csv) et les [franchissements](../257-reset/Montee.csv) situent PG à 2 V vers 440,835 µs après le début du banc. Crête locale de 3,442 V et crête WROOM de 3,437 V. Sur 480 à 500 µs, les deux ports restent autour de 3,436 V à vide. Le modèle maintient une tension supérieure à la consigne nominale pendant cette phase. Le premier [palier](../248-commutation/Direct-paliers.csv) de 555 à 599,9 µs impose la totalité des 195 mA demandés, avec 3,230 V minimum au WROOM et 3,242 V à U3. L’écart entre extrema au WROOM sur ce palier atteint 184 mV en incluant la réponse à la mise en charge. La mesure d’ondulation établie reste à faire séparément.

Entre 300 et 550 µs, [L1](../254-bobine/Courants.csv) atteint 2,506 A avec 0,886 A efficaces. La résistance de bobine dissipe 7,845 µJ et les pistes LX 0,968 µJ. La [source](../255-source/Energie.csv) fournit 289,301 µJ, dont 272,783 µJ transmis à VIN. La branche avant U3 atteint 1,521 A, dépasse le scénario H232 durant 63,219 µs au total et reste sous 3,20 V sur SYS estimé durant 9,235 µs. Les deux pics de courant surviennent à des instants distincts.

Le PG de ce modèle ne représente pas la libération de ESP_EN détaillée en [H257](../257-reset/README.md). La mise en charge à 550 µs est une sollicitation indépendante. Les contrôles suivants autorisent la comparaison H256 sur le banc réduit.

## Témoin complet à 800 µs

Le [journal LTspice](Direct.txt) contient douze mesures. La [relecture indépendante](Direct-brut.csv) des 287 436 points conservés concorde avec le journal à moins de 5 × 10⁻¹² en valeur absolue dans chaque unité SI. Les [écarts](Ecarts.csv) évaluent la lecture numérique du même calcul. LTspice avertit que le coefficient d’émission de certaines diodes du modèle vaut 0,01 et peut créer des difficultés numériques. La convergence physique et la stabilité en boucle fermée restent à confirmer.

| Grandeur du témoin | Résultat |
|---|---:|
| Premier passage de PG à 2 V | 440,835 µs |
| Sortie U3 maximale avant 550 µs | 3,44163 V |
| Pic dans L1 | 2,50614 A |
| Minimum U3 et minimum WROOM entre 600 et 700,1 µs | 3,28671 et 3,23083 V |
| Écart moyen entre U3 et le WROOM de 650 à 700 µs | 62,471 mV |
| Maximum WROOM après 700,1 µs | 3,29004 V |
| WROOM de 780 à 800 µs | 3,28714 à 3,28876 V |
| Ondulation crête à crête sur les 20 dernières µs | 1,626 mV |

Le minimum au WROOM sur l’échelon dépasse 3 V de 230,83 mV dans ce cas. Le [pilote avec inductances locales](../248-commutation/Qualification.csv) ne franchit pas PG. Toute extrapolation au PCB reste bloquée. Conserver H227. À la mise sous tension, les déficits de SYS de [H255](../255-source/README.md) et les défauts aval doivent encore être traités.

### Vérification reproductible

L’[archive](Archive.csv) identifie le fichier local par son empreinte. Le script [archive.py](archive.py) conserve le fichier binaire après deux lectures identiques au dernier pas. La trace compressée reste hors Git dans `~/.cache/cyclope-validation/H250/Direct-<SHA256_RAW>.raw.gz`. Le journal et les mesures sont versionnés. Rejouer sous environnement jetable à basse priorité avec les fichiers H248, H254 et H266 voisins.

```bash
python3 lecture.py lecture python3 relire.py
python3 lecture.py comparaison python3 comparer.py
```
