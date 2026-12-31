# 81 · La coupure doit aussi annuler le geste en cours

**Décision F5, F6, F7 et F8 — variante écartée.** Un seul relâchement après un défaut peut remettre la caméra en marche. La carte ne doit servir ni à un essai porté ni à une commande de fabrication. Garder [80](../80-effacement/README.md) comme témoin de laboratoire. Son défaut de point commun reste ouvert.

## Lire le schéma

Ouvrir [Verrou.pdf](Verrou.pdf) ou [le projet KiCad](KiCad/Protege.kicad_pro). Sur U2, la première bascule mémorise que le bouton a été relâché et arme la commande. La deuxième alterne marche et arrêt. Les entrées d’effacement sont actives à zéro.

1. Si le signal de vie disparaît, [U8](https://www.st.com/resource/en/datasheet/stwd100.pdf) abaisse WDOUT. R29 de 10 kΩ isole partiellement SAFE, qui efface la première bascule. R13 passe à 4,7 kΩ vers NTIME.
2. En parallèle U9 transmet le niveau à VALID. Le [tampon à drain ouvert U3](https://www.ti.com/lit/ds/symlink/sn74lvc1g07.pdf) ramène MR_N à zéro sans imposer 2,8 V au domaine SYS. U3 et C10 de 100 nF reviennent sur la carte.
3. [U4](https://www.ti.com/lit/ds/symlink/tps3808.pdf) agit directement sur PERMIT, qui efface la deuxième bascule. ARM l’alimente par R27 de 4,7 kΩ et R28 de 100 kΩ le rappelle à zéro. La commande thermique arrive sur MR_N. Elle peut donc effacer la marche en laissant ARM actif.

Le troisième point explique le risque. Le bouton a déjà été qualifié quand la température redevient normale. Si le superviseur a libéré PERMIT avant le relâchement, le front suivant peut rallumer le produit. Deux chemins qui convergent sur une seule entrée ne constituent pas deux sécurités indépendantes.

## Expérience reproductible

Les [résultats groupés](bilan.txt) et les CSV sont produits par bilan.py à partir des neuf journaux LTspice. Les seuils de décision sur EN sont 0,4 V pour l’arrêt et 1,2 V pour la marche. Un essai de coupure exige d’abord la marche à 3,25 s ou à 4 s pour les deux séries de reprise.

|Banc|Question et observation|
|---|---|
|[voies](voies.csv) et [pont](pont.csv)|Avec le point de fonctionnement continu et C2 déjà chargé, le premier appui ne démarre pas la carte. Les 90 essais de pont dans cet état sont inexploitables pour conclure sur la coupure.|
|[froid](froid.csv)|Avec une montée de SYS en 5 ms, la marche normale est obtenue dans les neuf cas. Les neuf essais USB seul et les neuf essais avec bouton enfoncé dès le départ restent arrêtés. Les scénarios 2 à 8 passent de la marche à l’arrêt.|
|[creux](creux.csv)|SYS tombe à 0,7 V à 4,12 s pendant 100 µs, 10 ms ou 300 ms. Avec le bouton enfoncé de 3,8 à 5,4 s, EN remonte dans 8 cas sur 9. Aucun des neuf essais sans geste ne redémarre. Les essais à 3,2 V servent de témoins sans réinitialisation.|
|[chaud](chaud.csv)|Demande thermique à 4,2 s. Lorsqu’elle cesse à 4,5 ou 5 s, le relâchement à 5,4 s redémarre les six fois. Avec une fin à 5,3 s, le délai de 250 ms masque ce front trois fois. Sans geste, aucun redémarrage. Un nouvel appui distinct de 6 à 7,6 s fonctionne neuf fois.|
|[marges](marges.csv)|Sur impulsion de 10 µs, ARM forcé haut, un pont vers AON de 100 Ω ou 1 kΩ sur PERMIT annule la marge basse dans les 32 cas. Le courant de RESET dépasse le repère de 1 mA. Sur WDOUT, les 16 demandes du chien de garde avec ces mêmes ponts dépassent 1,2 mA. Les tensions calculées hors de ces budgets restent indicatives.|
|[Défauts après démarrage](defaut.csv)|Les 90 essais démarrent. Les ponts de 100 Ω et 1 kΩ sur SAFE permettent les 12 arrêts. Sur PERMIT, les mêmes ponts empêchent les 12 coupures. Sur WDOUT à 100 Ω, les trois gels persistent et les trois arrêts thermiques aboutissent.|
|[Témoin de creux 80](avantcreux.csv)|Aucun des neuf relâchements après creux profond ne redémarre la carte. Les neuf nouveaux gestes complets sont acceptés.|
|[Témoin thermique 80](avantchaud.csv)|Les neuf relâchements après défaut restent sans effet. Un nouveau geste complet est accepté neuf fois sur neuf.|

![Comparaison des bascules et de la tension EN lors du refroidissement](reprise.svg)

Pour lire les fichiers, scénario 3 signifie perte des impulsions et 4 demande thermique. Les cibles 0, 1 et 2 correspondent à SAFE, PERMIT et WDOUT. Dans les séries de reprise, le geste 0 laisse le bouton libre, le geste 1 traverse le défaut et le geste 2 est entièrement postérieur à sa disparition. Le coin change simultanément la capacité, le seuil et le délai initial. Les neuf cas ne sont donc pas des répétitions statistiques indépendantes.

La série rapide utilise deux tensions logiques, deux tensions SYS et deux combinaisons de tolérances. Le filtre de lecture retient 15 % et 75 % de la tension logique, avec 11 ns pour l’effacement d’après le [SN74HCS74, tableau 6.7](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf). La durée intégrée ne suffit pas à prouver la continuité d’une impulsion. Les seuils à 2,8 V, les résistances équivalentes des drains, les délais de propagation et la mémoire des bascules pendant un creux profond sont des hypothèses. Le banc lent impose le défaut thermique au lieu de prédire une température.

## Coût d’intégration

Sur [la carte](controle.txt) de 41 × 20 × 0,8 mm à quatre couches, le cuivre passe de 643,72 à 669,75 mm et de 101 à 107 vias. Trois routages automatiques ont été comparés. Le décalage manuel de la piste SAFE porte son écart minimal à AON de 0,17 à 0,25 mm sur la face avant. [Mesures géométriques](voisinage.csv) hors plans, avec rectangles englobants pour les pastilles. Le [DRC](drc.rpt) et l’[ERC](erc.rpt) passent. La [maquette](Cyclope-Voies.blend) vérifie les intersections de surface des nouveaux volumes avec le montage 80. Elle ne modélise ni les tolérances de montage ni les six fils vers la carte principale.

Les [cinq références concernées](catalogue.csv) figuraient en stock au relevé des fiches JLCPCB. Le [total](ensemble.csv) passe de 199 à 204 positions et de 61 à 62 codes. Aucun stock n’est réservé.

## Refaire et décider

Rejouer les neuf fichiers .cir avec LTspice 26 en conservant leurs noms et journaux. Lancer `bash verifier.sh` avec KiCad 9, pcbnew, Python, Shapely et Blender 5. Pour la figure, lancer `python3 courbes.py dossier_RAW` avec NumPy et les RAW transitoires standards de chaud81 et avantchaud81. Les tests de parité couvrent aussi la principale 77 et les touches 21.

Au banc isolé, relever simultanément SYS, ARM, PERMIT, SAFE et EN. Balayer les instants de relâchement autour de la fin de RESET puis recommencer après insertion du chargeur. Rejeter tout EN supérieur à 0,4 V après arrêt jusqu’au prochain geste complet. IN34, IN35 et IN36 restent ouverts. La prochaine architecture doit annuler le geste mémorisé et interdire la puissance même si la bascule de marche reste active.
