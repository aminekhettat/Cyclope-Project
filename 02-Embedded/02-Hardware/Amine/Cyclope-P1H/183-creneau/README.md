# H183 · Programmer le bus SCCB hors acquisition

**Tester la séparation des échanges et de la vidéo, sans l’utiliser comme sécurité.** Le [calcul](creneau.py) reprend le modèle [H174](../174-horloge/README.md) et les matrices V33 propres à chaque carte. La charge du capteur reste imposée pour isoler l’effet des traducteurs. La veille du capteur, la possibilité de lire ses registres dans chaque état et les délais de retour à la vidéo restent à vérifier sur la référence fournie.

| Acquittements passant la garde IO à 40 mΩ, sur 48 | H164 | H179 | H182 |
|---|---:|---:|---:|
| Trame en cours | 7 | 13 | 33 |
| Seul PCLK commute | 12 | 26 | 36 |
| Aucune transition vidéo | 18 | 26 | 36 |

Les [1 008 lignes](Cas.csv) conservent les mêmes indices de scénario, même lorsque plusieurs combinaisons nominales donnent le même cas physique au repos. Aucun passage à 80 mΩ. La désactivation du périphérique de réception ESP32 ne garantit pas que les sorties du capteur cessent de commuter.

Sur H182, à XCLK 20 MHz et sans transitions vidéo, 12 cas sur 12 passent en continu. La garde minimale de 34,93 µV impose une vérification transitoire avant toute décision. À 24 MHz, 24 sur 36 passent et le pire déficit atteint 147,91 µV. Voir le [bilan par état](Bilan.csv).

## Allocation firmware et essai

Regrouper les réglages non urgents entre acquisitions uniquement si un état compatible SCCB est confirmé. Observer simultanément XCLK, PCLK, les données, SDA et DOVDD par rapport à la masse du module. Vérifier la première trame après reprise. Une commande d’arrêt ou une panne garde la priorité, même si la vidéo ne s’arrête pas. Conserver l’inhibition et le diagnostic des rails.

Depuis ce dossier, sous jetable.py à priorité basse, utiliser `python3 cpu.py trois python3 creneau.py`. Le script recoupe chaque point en trame avec les grilles H174 et H182. [AMDEC](AMDEC.csv) et [admissions](ChargeCPU.csv).
