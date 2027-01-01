# H109 · Qui maintient RESETB quand le 3,3 V disparaît ?

**Décision avant routage.** Conserver la porte locale comme témoin d’essai, écarter le filtre RC seul. La porte protège un reset déjà commandé par la bascule. Elle ne garantit pas la continuité lorsque GPIO12 seul impose le niveau bas. Une remontée de RESETB pourrait aussi activer les trois OE vidéo de [H105](../105-autorisation-video/README.md). Ne pas intégrer cette variante au schéma produit.

[Exigences](exigences.md) · [Schéma différentiel](DVP.pdf) · [AMDEC](AMDEC.csv) · [Résultats](verification.txt) · [Stock et prix](catalogue.csv)

## 1. Modification étudiée

Conserver U601 sur V33, le double transistor Q601, le rappel de 1,5 kΩ sur DOVDD, GPIO12 en drain ouvert, la chaîne PWDN et la porte XCLK de [H60](../60-autorisation/interface.md). Déconnecter la sortie complémentaire de la seconde bascule de la grille de reset. Utiliser à sa place la sortie de U109, [SN74LVC1G132DCKR](https://www.ti.com/lit/ds/symlink/sn74lvc1g132.pdf), alimentée par DOVDD et découplée par 100 nF. Les entrées reçoivent Q2 directe, rappelée à la masse par 4,7 kΩ, et EN_CORE. Quand l’une est basse, la sortie NAND haute commande le transistor de mise à zéro. Le rappel Q2 consomme environ 702 µA sous 3,3 V en capture.

La fiche TI donne les seuils Schmitt à 2,3 et 3 V. Les seuils descendants de 0,58 et 1,16 V du banc explorent leur dispersion sans garantie d’interpolation à 2,8 V. À alimentation nulle, la spécification Ioff à 5,5 V vaut ±10 µA par broche testée. Elle ne caractérise pas le trajet complet pendant une rampe. Sous 1,65 V, aucune fonction active de U109 n’est créditée. La disparition de DOVDD reste à couvrir. Le montage ne coupe pas les quatre chemins d’injection de [H107](../107-isolation-commandes/README.md).

L’alternative consistant à alimenter directement une [74LVC74A Nexperia](https://assets.nexperia.com/documents/data-sheet/74LVC74A.pdf) par DOVDD impose notamment 10 ns/V à partir de 2,7 V sur les entrées. Le rappel de 4,7 kΩ sous 60 pF ne garantit pas cette pente en libération. À 1 V, la pente inverse RC serait de 282 ns/V. Le remplacement direct est écarté malgré les entrées Schmitt et la disponibilité des versions PW et BQ.

## 2. Essais de perte de commande

[72 cas LTspice](local.csv). À 1 µs, GPIO12 est libéré. Deux coins corrélés font varier DOVDD de 2,716 à 2,884 V, la charge de Q2 de 15 à 60 pF, celle du reset de 153,1 à 43,1 pF et le rappel interne supposé de 100 à 10 kΩ. Le témoin H60 force la perte de la commande de grille pendant 3 µs. La variante locale place Q2 en haute impédance tout en maintenant EN_CORE haut. Le cas local_EN conserve Q2 et impose une chute rapide de la commande EN interne au modèle. Le dernier scénario maintient les deux entrées hautes si le système était armé.

|État initial sans capacité ajoutée|H60|Porte locale, Q2 flottante|
|---|---:|---:|
|Inhibition par la deuxième bascule, pic RESETB|2,884 V|2,99 mV|
|GPIO12 seul à zéro, pic RESETB|2,884 V|2,927 V|
|Capture en cours, niveau à 3,99 µs|2,884 V|2,99 mV|

Depuis la capture, la porte locale ramène RESETB sous 0,4 V en 78 à 510 ns dans le modèle sans délai interne de propagation. Le terme dominant au coin lent se recoupe par 4 747 Ω × 60 pF × ln(3,418/0,58), soit environ 505 ns. Si Q2 et EN_CORE restent hauts, la porte ne peut pas forcer le reset. La remontée au-dessus de DOVDD provient notamment du couplage grille–drain modélisé. L’écrêtage réel est inconnu.

## 3. Ordre des commandes et reprise

[32 cas LTspice](ordre.csv). Chronologie comprimée, second front représenté par la montée de Q2 à 3 µs. GPIO12 est relâché à 4 µs selon l’ordre H60 ou dès 2 µs dans la variante anticipée. La perte intervient à 3,2 µs avec ou sans montée préalable de Q2. À 6 µs le banc impose Q2 nul ou restaure son ancien état. Il ne simule pas les états internes de U601 en sous-tension. Conserver les temporisations réelles de H60 dans le firmware.

Avant le deuxième front, le maintien est efficace. Après le front, une libération anticipée ne résout pas la perte en capture et retire une barrière contre un front parasite. Garder l’ordre H60. Les huit cas qui restaurent Q2 haut sans nouvel ordre atteignent plus de 2,307 V à 19,9 µs. Il faut donc assurer l’effacement effectif de la bascule. La porte NAND ne mémorise aucun défaut.

Un condensateur de 4,7 nF directement sur RESETB limite le pic après perte à 0,291 V dans le scénario H60 étudié, mais allonge la montée à 80 % à 9,59 µs et la descente sous 0,4 V à 669 ns. Le courant de drain calculé pendant la reprise du maintien atteint 118 mA dans ce cas. L’essai à 470 pF donne même 263 mA. Les parasites de pistes et la limitation réelle du transistor restent inconnus. Ne pas dimensionner un composant sur ces seules pointes.

## 4. Filtre série et arrêt interrompu

[48 cas LTspice](filtre.csv). Après une capture, GPIO12 tire RESETB à zéro pendant 20 ns à 10 µs avant de se déconnecter. Le banc impose ensuite le maintien matériel après 530 ns. Un condensateur de 4,7 nF ±5 % rejoint la masse via 47, 100, 150 ou 220 Ω à ±1 %. Le modèle inclut les 10,5 pF supplémentaires des trois OE de H105.

|Résistance|Pic de courant dans la branche RC|Pic RESETB après 1 µs de commande|Après 10 µs|
|---|---:|---:|---:|
|47 Ω|56,36 mA|0,849 V|0,463 V|
|100 Ω|27,56 mA|1,234 V|0,554 V|
|150 Ω|18,62 mA|1,513 V|0,631 V|
|220 Ω|12,82 mA|1,798 V|0,731 V|

Dans 20 cas, le signal descend sous 0,4 V puis remonte au-delà de 20 % de 2,884 V. Ce critère de travail indique une perte de marge, sans prouver un redémarrage du capteur. Le prochain essai doit mémoriser l’ordre de reset indépendamment de la tenue de GPIO12, sans empêcher les deux fronts de démarrage ni modifier l’ordre de coupure des rails.

## 5. Périmètre et vérification

[KiCad](kicad.txt) vérifie uniquement les trois ajouts du banc, pour 0,0552 à 0,078 USD hors pose et un rectangle de 18,33 mm². Les deux passifs sont en 0402. ERC, géométrie à 0,15 et 0,20 mm et parité sans erreur. Quatre connexions restent à réaliser dans la projection sur quatre couches. J0 représente les interfaces du reste du produit. Aucun placement ni routage de série validé.

Exécuter banc.py, ordre.py et filtre.py avec Python 3, puis les trois .cir dans LTspice 26.2.1 en mode batch et enfin `python3 -B controle.py`. Comparer la sortie à verification.txt. La première tentative de mesure du courant de drain ne sauvegardait pas ce courant. Le banc phaseH109 corrigé mesure le courant via une source idéale de 0 V. Les résultats retenus viennent de ce second calcul. Rejouer kicad.py avec KiCad 9 dans une copie.

Les modèles sont comportementaux à 27 °C. Le MOS de niveau 1 reprend les hypothèses H60. Les journaux local et phase signalent des dimensions de canal inférieures aux recommandations du modèle. Le rapport W/L vaut 1, sans géométrie physique identifiée. Aucun modèle constructeur de la chaîne ni mesure sur module. Les seuils de 20 et 80 % sont des critères de comparaison. Les rampes simultanées, l’état de la grille sous DOVDD nul, l’isolement vidéo et le courant admissible du WROOM restent à qualifier.
