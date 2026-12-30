# 05 · F7 · Peut-on garantir un arrêt persistant ?

**Décision — écarter les deux versions de ce banc pour le produit.** Les [schémas témoin](Temoin.pdf) et [révisé](Verrou.pdf) montrent pourquoi un simple filtre RC ne garantit pas la durée d’un geste. Aucun lien physique avec BAT6 à ce stade.

## Chemin logique

J1 fournit AON (2,8 ou 3,2 V), la masse et SAFE. Le banc externe doit maintenir SAFE bas pendant la montée de tension, puis en défaut pendant au moins 20 ms. PB est relié à la masse par le bouton. Observer EN à vide et ARM. Le [74HC14](https://assets.nexperia.com/documents/data-sheet/74HC_HCT14.pdf) met en forme les tensions RC. La première bascule du [74HC74-Q100](https://assets.nexperia.com/documents/data-sheet/74HC_HCT74_Q100.pdf) mémorise le relâchement. Elle libère la deuxième qui inverse RUN à chaque front montant de PRESS. R7 et R9 donnent EN ≈ 0,909 × RUN à vide.

Sur le témoin, D2 et R4 réalimentent SAFE quand la commande se déconnecte. Dans la révision, le [SN74LVC1G08](https://www.ti.com/lit/ds/symlink/sn74lvc1g08.pdf) sépare SAFE du réseau de décharge et combine SAFE avec NTIME. Après qualification de l’appui, la tension du temporisateur atteint le seuil relatif s en −R C ln(1−s). Avec 200 kΩ, 22,2 µF et s = 60 %, la durée nominale est 4,07 s.

## Résultats LTspice 26.2.1 et KiCad 9

Deux alimentations et trois couples (fraction de capacité, seuil relatif) donnent six essais par scénario. Les couples (0,55 × 0,45), (1 × 0,60), (1,15 × 0,72) sont exploratoires. Les deux appuis normaux durent 1,8 s chacun. Les fenêtres sont définies dans les fichiers .cir. Un maximum supérieur à 0,4 V enfreint le critère OFF. Il ne prouve pas un niveau haut exploitable.

|Cas|Observation témoin|Observation révision|
|---|---|---|
|0 câble seul, 1 maintien initial, 5 appui de 120 ms avec rebond|EN reste bas|EN reste bas|
|2 marche puis arrêt|6/6 en marche entre les gestes, 6/6 arrêtés à la fin|4/6 en marche entre les gestes, 6/6 arrêtés à la fin|
|3 défaut après marche, 4 pendant le geste|Arrêt en fin de cas. Cas 4, deux activations avant défaut|Même observation|
|6 blocage après armement|6/6 actifs en fin de test|6/6 éteints à la fin, mais EN dépasse 1,2 V pendant 1,46 à 6,50 s|
|7 nouveau geste après défaut|6/6 actifs à la fin|4/6 actifs à la fin|

Les 24 essais de rupture de chaque version combinent absence initiale ou déconnexion à 2,6 s et rappels de 10 ou 100 kΩ. Avec 100 kΩ entre 4 et 4,9 s, SAFE atteint 1,197 à 1,393 V sur le témoin, contre 0,321 mV maximum après séparation. La sortie tardive reste basse dans les deux modèles. Le niveau intermédiaire du témoin ne donne aucune garantie en logique réelle.

## Reproduction et limites

Lancer python3 schema.py pour contrôler les 90 broches connectées de la révision. Les deux ERC sont joints. Exécuter python3 perte.py puis python3 revision.py, les quatre .cir avec LTspice -b, puis python3 resultats.py pour obtenir [144 lignes](mesures.csv). Le journal témoin porte son nom initial action.cir, fichier identique à temoin.cir. Les durées intégrées au-dessus de 1,2 V concernent la révision seulement.

Les portes idéales ignorent hystérésis, courants de fuite réels et alimentation partielle. Vusb est un repère temporel indépendant. Aucun essai ne valide encore un branchement USB sur le circuit réel. Restent le superviseur, les couplages via le chargeur et les E/S, les fronts lents, le courant OFF, la décharge des rails et la résistance aux décharges électrostatiques. Maintenir ouverts F7-H et V7.

La [nomenclature](nomenclature.csv) du banc révisé comporte les codes catalogue [U1](https://jlcpcb.com/partdetail/Nexperia-74HC14PW118/C5606), [U2](https://jlcpcb.com/partdetail/Nexperia-74HC74PW_Q100118/C547155), [U3](https://jlcpcb.com/partdetail/TexasInstruments-SN74LVC1G08DBVR/C7666) et [diodes](https://jlcpcb.com/partdetail/C2128). Recontrôler boîtiers et stocks avant toute commande.
