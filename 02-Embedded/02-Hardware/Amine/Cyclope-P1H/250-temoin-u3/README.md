# H250 · Diagnostic du démarrage TPS63802

**Banc témoin, aucune modification du PCB.** Le [pilote H248](../248-commutation/README.md) révèle une excursion de VIN pendant le démarrage. L’expérience sépare les effets des inductances de découplage et de leurs couplages du reste du circuit. La source, la bobine, les résistances, les onze capacités avec ESR, le pont de réglage, le modèle TI, le trajet de liaison U3 vers le WROOM, les charges et les paramètres LTspice restent inchangés.

| Circuit | Inductances de découplage à l’entrée | Inductances de découplage à la sortie | Mutuelles conservées |
|---|---|---|---:|
| [Pilote H248](../248-commutation/U3H227.cir) | Oui | Oui | 39 |
| [Direct](Direct.cir) | Non | Non | 0 |
| [Entree](Entree.cir) | Oui | Non | 3 |
| [Sortie](Sortie.cir) | Non | Oui | 36 |

Seul Direct est lancé sur 800 µs à ce stade. Le contraste à 310 µs motive les [deux essais courts H251](../251-amorcage/README.md) pour départager les réseaux. Si Direct échoue également, vérifier les écarts avec H07 avant tout classement. Le retrait des inductances représente un témoin mathématique. Il n’autorise ni la suppression des condensateurs ni l’acceptation d’une tension calculée sur la carte.

Sous jetable.py à priorité basse, python3 cpu.py banc python3 temoin.py reconstruit les circuits et contrôle leurs invariants. Utiliser python3 lancer.py Direct pour le témoin. Examiner le journal et les mesures de démarrage avant de comparer la réponse à la charge. L’absence de tension nominale invalide la comparaison des échelons dans ce modèle à charge limitée.
