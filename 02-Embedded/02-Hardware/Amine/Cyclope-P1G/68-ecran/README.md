# F5, F6, F7 · Faut-il isoler la tempe par un écran externe ?

**Écarter cet ajout pour la version courante.** L’écran réduit la température de la surface accessible devant la carte. La coque sous l’écran chauffe davantage. Les sondes du [verrou 67](../67-plages/README.md) restent sur cette coque. Déplacer les deux sondes sur l’écran masquerait cet échauffement. Garder la protection et mesurer la puissance réelle avant tout changement de seuil.

[Assemblage d’étude](Cyclope-Ecran.blend) · [Circuit thermique](ecran68.cir) · [Journal LTspice](ecran68.log) · [96 mesures simulées](mesures.csv)

## Lire les résultats

À 35 °C ambiants, les valeurs suivantes sont les maxima en °C des quatre combinaisons convection et support pour chaque configuration sur deux heures. La colonne accessible désigne uniquement la zone couverte, sans préjuger du contact ailleurs. Les deux courants viennent du [modèle radio](../15-budget/radio.csv) à 10 ko par image et 10 Mbit/s utiles, à 5 puis 10 images/s. Le débit reste à démontrer.

|Courant|Air interposé|Surface accessible|Coque avant|Cellule|Carte|
|---:|---:|---:|---:|---:|---:|
|98,4 mA|sans écran|42,86|42,86|42,79|53,40|
|98,4 mA|2 mm|41,67|43,01|42,85|53,49|
|98,4 mA|4,5 mm|40,97|43,10|42,89|53,54|
|136,8 mA|sans écran|45,92|45,92|45,84|60,55|
|136,8 mA|2 mm|44,26|46,13|45,92|60,67|
|136,8 mA|4,5 mm|43,29|46,24|45,97|60,74|

Même à 60 mA et 35 °C, la température moyenne avant franchit 37,35 °C dans les douze combinaisons. La coupure est désactivée **uniquement dans le calcul**. La durée avant arrêt réel dépend du retard et de la position des sondes. On ne peut déduire de ces maxima ni une température de peau ni une durée de fonctionnement garantie.

## Vérifier les hypothèses

Le [lot 65](../65-tempe/README.md) fournit le réseau initial. 1 V représente 1 °C et 1 A représente 1 W. Pour éviter de compter deux fois la surface, on soustrait 1 012 mm² à la zone avant exposée avant d’ajouter l’écran. La conductance entre coque et écran additionne air immobile, échange radiatif linéarisé et quatre cales. Les hypothèses de calcul sont 0,026 et 0,2 W/(m·K) pour air et plastique et 5 W/(m²·K) pour le rayonnement. L’écran isotherme de 2 J/K échange avec l’air comme la face initiale. La colonne panneau reste artificiellement à la température ambiante sans écran. La résistance interne du panneau, les jets d’air, les cheveux, le contact humain et les pertes locales RF restent à caractériser.

Les 96 cas croisent deux ambiances, quatre courants, deux coefficients d’échange, deux résistances de support et trois configurations. Les 16 témoins sans écran à 60 et 250 mA reproduisent le pic du lot 65 à 0,01 °C près. Cela vérifie la cohérence du modèle.

## Contrôler l’intégration

Dans Blender, la plaque de 46 × 22 × 1,2 mm est portée par quatre cales de 4 × 3 mm sans perçage. Les [quatre essais de placement](jeux.txt) vérifient les intersections de surfaces des deux côtés avec les pièces fixes. Les cales touchent nominalement la paroi. Le patin commence 4 mm après la plaque en X. Les attaches mobiles sont exclues du calcul de collision. La scène conserve la variante côté Y négatif de 4,5 mm. Sa saillie vaut 5,7 mm et son volume ajouté 1,43 cm³. Fixation, arrondis, drainage, déformation sous effort et tenue aux vibrations restent à concevoir si la piste est reprise.

Aucun changement électrique. [Les contrôles KiCad](verifier.sh) relancés sur la principale 64, le verrou et la sonde 67 et les touches 21 donnent zéro violation ERC ou DRC, zéro liaison ouverte et zéro divergence de parité. Les huit rapports sont dans ce dossier.

Depuis ce répertoire, exécuter LTspice en mode batch sur ecran68.cir puis lancer les commandes suivantes.

```sh
python3 bilan.py
bash verifier.sh
blender -b ../66-fils/Cyclope-Fils.blend --python-exit-code 1 -P ecran.py
```

Pour instruire IN26, cartographier sur mannequin les deux flancs et le pack avec sondes indépendantes. Relever simultanément courant, température CTN, MR_N et tension caméra. Vérifier la détection après décollement simulé sur banc hors port. Aucun risque clôturé.
