# H99 · Les onze entrées vidéo avant, pendant et après une pointe de courant

**Décision.** Garder le raccordement direct comme témoin de mesure. Le pire intervalle est ici celui qui précède la pointe. Interdire la validation de la liaison sur le seul palier de consommation. Le routage reste suspendu.

## Résultat en source haute

Le [journal LTspice](../94-capture/gearH94.log) clôt les deux cycles du [modèle TPS63802 adapté de TI](../94-capture/gearH94.cir). Le cas 2 utilise une source de 4,4 V, 120 mΩ en série, 24 µF et le pont 56 560 / 9 990 Ω. La charge agrégée passe de 65 à 400 mA puis revient à 65 mA. Les 225 382 points du second cycle couvrent 760 µs. Le premier cycle concorde bit à bit avec H97. Avertissement de modèle sur le coefficient de diode. Le cas H07 à 858 mA utilise une autre méthode numérique, donc les écarts ne mesurent pas uniquement l’effet du courant.

| Intervalle en µs | Maximum au WROOM | Marge haute si VOH = 95 % de DOVDD | VOH relatif requis pour +50 mV |
|---|---:|---:|---:|
|530 à 570|3,4431 V|−7,40 mV|97,13 %|
|570 à 675|3,3502 V|+62,30 mV|94,55 %|
|675 à 760|3,3680 V|+48,94 mV|95,04 %|
|Enveloppe de calcul|3,4650 V|−23,79 mV|97,73 %|

Les [limites](limites.csv) croisent les maxima LTspice et les 65 configurations de [H65](../65-interface-dvp/README.md) respectant les rails parmi 96. La marge vaut VOH ramené à la masse ESP moins 0,75 fois la tension du WROOM. Le ratio nécessaire est déduit par variation linéaire de l’amplitude, arrondi par excès ici. Les 50 mV sont une réserve d’étude. À 95 %, 48 cas sur 65 passent avant la pointe, 65 pendant et 65 après. Pour garder 50 mV, il en reste 48, 65 et 60. À 90 %, le minimum avant la pointe est voisin de −143 mV. La [table des enveloppes par µs](marges.csv) diffère de 0,018 mV du calcul direct avant la pointe par découpage des bornes. Ces croisements conservatifs ne présument ni de l’activité du capteur au démarrage ni de la simultanéité des extrema.

## Contrôle temporel des alimentations

Les [24 rejeux ngspice](ng.csv) appliquent les enveloppes du cas 2 par microseconde au banc de nappe H94 de 550 à 760 µs, avec 1 µF local, deux alimentations amont, deux chutes de régulateur, deux résistances et trois couples pas/phase. À 40 mΩ par branche, IO reste au-dessus du seuil de 6,34 mV et la marge haute à 95 % vaut +30,67 mV au pire. À 147,106 mΩ, IO passe 4,95 mV sous le seuil. Le changement de pas de 10 à 5 ns déplace les résultats de 0,004 mV maximum, le déphasage déplace la marge haute de 1,61 mV au plus. Le résultat plus favorable du rejeu tient à la fenêtre et au choix de nappe restreints. Il ne couvre pas les 65 configurations.

## Réception avant routage

- Mesurer simultanément V33 au module, DOVDD au capteur, décalage des masses et niveaux des huit données, PCLK, HREF et VSYNC au récepteur. Consigner le pire bit par phase, température, force du pilote et nappe. Demander la garantie VOH à 2,8 V. La sensibilité à 3,3 V de [H85](../85-interface-dvp/README.md) concerne les niveaux reçus après adaptation. Garder DOVDD à 2,8 V.
- Vérifier les temps d’établissement et de maintien sur les deux fronts selon [H91](../91-force/README.md), puis la fréquence XCLK réellement obtenue selon [H92](../92-horloges/README.md). Ne pas confondre XCLK et PCLK. Tester SCCB à 100 kHz en drain ouvert, avec rappels de 1,5 kΩ au DOVDD commuté, sans rappel 3,3 V.
- Appliquer [H98](../98-commutateurs/README.md) pour l’ordre des rails et les défauts. Mesurer l’injection hors tension avant de choisir entre liaison directe et adaptation isolée H95. Aucun ajout à la BOM produit.

## Reproduction

Avec le RAW complet d’origine, lancer python3 extraire.py CHEMIN/gearH94.raw puis python3 rejouer.py avec ngspice dans le PATH. Une nouvelle exécution peut avoir une empreinte différente. Avec les CSV et le journal fournis, python3 analyse.py suffit au recoupement.
