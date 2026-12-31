# H50 · Boutons et secours par l’AXP2101

**Décision provisoire.** Ne pas intégrer le partage de B1 par double diode au schéma produit. Tester en priorité la voie native [H51](../51-interruption/README.md). Conserver le bouton physique et sa protection ESD. Aucun verrou externe.

## Gestes

[Modèle Python](commandes.py), [stimuli](essais.py) et [résultats](gestes.csv). Exécuter python3 -B essais.py. Les 43 tests passent après deux corrections. Évaluer le seuil de maintien avant le relâchement confirmé et expirer un simple avant de traiter une nouvelle pression à 351 ms. Échantillonnage idéal à 1 ms et 30 ms de stabilité complète après le premier échantillon. Le double est daté du second relâchement. Un geste long sur la seconde pression remplace le simple en attente. Tester l’effet de cette règle avec les utilisateurs.

B1 prime, B2 et B3 transmettent les gestes sans connaître le menu. Confirmation et accords optionnels désactivés. Le modèle simule une qualification de touche locale, sans BLE, ordonnanceur, temporisation RTC ni perte de puissance. La variable force représente l’exigence à 8 s, sans preuve de l’effet du PMIC. Ce banc ne transforme pas le firmware existant en version fonctionnelle.

## Pourquoi écarter les deux diodes

[BAT54C,235](https://assets.nexperia.com/documents/data-sheet/BAT54C.pdf) en SOT-23, A1 vers PWRON, A2 vers GPIO1 RTC avec 10 kΩ à V33, cathode commune vers B1 à la masse. Le constructeur indique 320 mV maximum à 1 mA sous impulsion à 25 °C. La fuite spécifiée à 25 V ne décrit pas la fuite à chaud à quelques volts. [Disponibilité JLCPCB](catalogue.csv) observée pour C549274. Aucun achat.

[480 cas statiques LTspice](statique.csv), 24 conditions par groupe. VINT hypothétique 1,8 à 4,2 V, rappel interne 70 à 130 kΩ autour des 100 kΩ documentés, ESP à 3 ou 3,6 V. Seuils PWRON 0,8 et 1,3 V, ESP 25 et 75 % de VDD. Les modèles linéaires imposent 50 Ω en conduction, VF à 1 mA de 0,32 / 0,48 / 0,75 / 0,90 V et résistances inverses équivalentes à 2 µA / 20 µA / 25 nA / 1 µA sous 3 V. Les deux derniers sont des comparaisons silicium génériques. Aucune probabilité ni caractérisation de lot. La source inactive est forcée à 0 V, ce qui mesure le courant possible sans prédire la tension d’un rail flottant.

|Test|0,32 V|0,48 V|0,75 V|0,90 V|
|---|---:|---:|---:|---:|
|Deux domaines actifs, marges négatives sur 24|0|0|0|24|
|VINT absent|0|0|0|12|
|V33 absent|0|4|0|24|
|Rappel bas parasite de 30 kΩ sur GPIO|9|9|15|24|
|Fuite du contact de 100 kΩ vers masse|0|0|0|24|

Avec V33 absent, la deuxième enveloppe donne jusqu’à 16,38 µA de retour et une marge minimale de −114 mV. Une marge négative signifie perte de garantie logique, pas nécessairement un allumage. Une marge presque nulle reste impropre à la qualification. Les cases 0 ne prouvent ni immunité ESD ni tolérance à l’injection.

Deux transitoires ont stagné. Après accord, arrêt limité à ces deux processus et conservation des [400 points avec limitation de courant](toucheH50-partiel.csv) et [356 points avec résistance inverse](contactH50-partiel.csv). Extraire avec extrait.py sur les RAW LTspice archivés localement. Les deux balayages se recouvrent. Au coin de fuite élevée sans V33, respectivement 16 et 4 pertes de garantie sur 24. Ces différences motivent un essai à chaud. Seule la [matrice DC](statiqueH50.cir) est complète pour les contacts. La temporisation des boutons est traitée séparément.

## Autorisation du convertisseur

[540 coins calculés](marges.csv) avec dérive opposée de 1 %, fuite hypothétique ±1 µA et source de Thévenin. Seuils EN du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) de 1,13 V à la montée et 0,97 V à la descente pour garantir la décision. À PWROK 1,8 V derrière 100 kΩ, les minima calculés sont 0,525 V avec 160/137 kΩ, 0,800 V avec 10/100 kΩ et 1,264 V avec 10/330 kΩ. Ce dernier pont perd néanmoins la garantie dans 4 des 180 conditions. Le charger sur la broche 29 peut provoquer un reset si le contrôle de PWROK est actif. Ni le type de sortie ni sa force ne sont validés.

[Simulation du convertisseur](enableH50.cir) avec le [modèle TI adapté](../../Cyclope-P1F/Complement/TPS63802_TRANS.LIB), SYS imposé 4,4 V, 16 µF de sortie, charge 1 kΩ et pont FB proposé en H48. Une impulsion de PWROK constitue une hypothèse. Elle ne modélise ni l’AXP ni la cause d’allumage. Vérifier la décharge de V33 et CHIP_PU sous USB, avec la charge réelle. La chute de EN ne suffit pas à démontrer l’arrêt du produit.

[Point intermédiaire](avance.csv) produit par avance.py depuis les traces RAW. Les quatre premiers essais terminés dans l’ordre 0 à 3 donnent respectivement 0,232 V puis 3,202 V crête sur EN, avec 34 µV crête sur V33. Ces impulsions de 2, 10 et 100 µs ne représentent pas une présence durable. Les résultats des cas 4 à 7 sont présentés ci-dessous. Les fichiers .cir sont des bancs à ouvrir dans LTspice 26.2.1, avec la bibliothèque indiquée dans le même répertoire pour enableH50. Lancer ensuite controle.py pour exploiter les journaux .log et marges.py pour le balayage analytique.

## Résultat final des huit essais du convertisseur

[Mesures des huit essais](convertisseur.csv) et [chronologie échantillonnée chaque µs](chronologie.csv). Les maxima sont extraits des échantillons RAW avant rééchantillonnage. La session initiale s’est terminée au cours du dernier cas. Les sept traces complètes ont été conservées. Les 12 octets incomplets de l’échantillon final du cas interrompu sont ignorés. Reprise du seul dernier cas avec [finH50](finH50.cir), paramètres et modèle identiques. Même tension ESP à 300 µs sur le fragment et sur le nouvel essai. Les [mesures LTspice](finH50.log) concordent avec la lecture du RAW à 10 µV ou 10 µA près. Le script python3 traces.py lit les deux traces compressées, dont seul le chemin local du titre a été retiré. Le journal de fin contient les avertissements numériques du modèle.

|PWROK pendant 500 µs|R source|Crête EN|Crête V33|Crête L1|V33 à 549 µs|
|---|---:|---:|---:|---:|---:|
|3,3 V|100 Ω|3,202 V|3,365 V|1,337 A|3,336 V|
|3,3 V|100 kΩ|2,475 V|3,365 V|1,336 A|3,337 V|
|1,8 V|100 Ω|1,747 V|3,365 V|1,332 A|3,337 V|
|1,8 V|100 kΩ|1,350 V|3,365 V|1,342 A|3,337 V|

Le pont 10/330 kΩ permet le démarrage du modèle sous les quatre sollicitations. SYS vaut 4,4 V et la charge 1 kΩ. Ce banc ne couvre pas le démarrage radio ni les seuils usine du PMIC. Les pointes dans L1 ne sont pas assimilables au courant soutiré à l’USB.

À 549 µs, soit environ 39 µs après le front descendant de PWROK, EN est inférieur à 10 mV alors que PG et V33 dépassent 3,3 V dans les quatre cas. La table 9-1 du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) prévoit PG bas pour EN bas avec VIN au-dessus du seuil UVLO descendant. La table décrit un état logique et ne fixe pas ici le délai de propagation. Dans la bibliothèque utilisée, lignes 145 à 167, la chaîne de PG dépend de FB et des états de protection. On n’y trouve pas d’entrée EN directe sur la porte de sortie. Il faut mesurer le délai réel et la durée du niveau bas. L’écart n’établit pas une défaillance du composant. [H55](../55-secours/README.md) expose le cas où PG est absent et présente les conditions de réinitialisation. Ne pas valider le schéma tant que cette incertitude subsiste.
