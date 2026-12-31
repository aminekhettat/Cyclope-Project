# H26 · Comparaison des contrôleurs de touche

**Ne pas remplacer le TPS3424 par le MAX16150A à ce stade.** Le second raccourcit le masquage de l’arrêt et économise deux poses, mais la somme des surfaces d’empreintes augmente de 1,09 mm². L’arrêt forcé demande de 6,4 à 9,6 s et les deux mémoires externes restent nécessaires dans le circuit testé. Conserver H23 comme témoin. Aucun verrou n’est qualifié pour le produit.

[Schéma étudié](Verrou.pdf) · [Impact à périmètre égal](impact.csv) · [Résultats](bilan.txt) · [AMDEC](AMDEC.csv) · [Catalogue](catalogue.csv) · [Fiches et empreintes SHA-256](sources.csv)

## 1. Sélection avant simulation

Prix indicatifs par pièce hors assemblage. Stocks relevés chez JLCPCB au moment de la comparaison. Les temps d’inhibition correspondent aux références considérées.

|Contrôleur|Stock|USD|Arrêt ignoré après activation|Motif de la décision|
|---|---:|---:|---:|---|
|[TPS3424A11C13A](https://www.ti.com/lit/ds/symlink/tps3424.pdf) C48705347|161|1,31–1,96|495–605 ms|Référence propriétaire. Durées programmables, H23 et H25|
|[MAX16150AUT+T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX16150.pdf) C3688042|121|6,04–8,40|40,96–92,16 ms calculés|Tester le gain sur les défauts précoces. La version B ne coupe pas sur appui prolongé|
|[LTC2954CTS8-1](https://www.analog.com/media/en/technical-documentation/data-sheets/2954fb.pdf) C683782|1 289|5,02–6,71|400–650 ms|ONT et PDT restent nécessaires pour reproduire des durées personnalisées. Seuil KILL de 0,57 à 0,63 V intéressant pour une liaison à V33|
|[LTC2950ITS8-1](https://datasheet.lcsc.com/datasheet/pdf/2d827d90ea14e9ef7ed17a2f06bb98c9.pdf) C462644|468|4,00–6,78|400–650 ms|Arrêt après interruption temporisé de 800 à 1 300 ms, interaction à revoir avec la touche multifonction|
|[LTC2955ITS8-1](https://datasheet.lcsc.com/datasheet/pdf/2717910248ee65d1dd31302f39b9b8f5.pdf) C473668|749|4,88–7,22|304–720 ms|Entrée ON susceptible d’autoriser le démarrage automatique, à neutraliser. Pas de réduction garantie du masquage|

Les trois LTC restent au stade de la comparaison documentaire. Aucun schéma de remplacement proposé pour ces références. Les LTC2950 et LTC2954 annoncent environ 6 µA typiques, le LTC2955 1,2 µA. Le TPS3424 annonce 18 nA typiques à 3 V et le MAX16150A 10 nA à 5 V en veille dans leurs conditions respectives. Ces valeurs ne permettent pas de départager les autonomies du produit. Le superviseur SYS et les fuites du verrou restent à compter.

## 2. Modification à fonctions conservées

Partir du [verrou H23](../23-kill/pilote100/Verrou.pdf). Remplacer U84 et supprimer C82 et C83 qui réglaient l’appui court et l’arrêt forcé. U84 en SOT-23-6, broches 1 à 6 dans l’ordre PB_IN, GND, SYS, OUT vers DEM, INT_N et CLR_N. PG commande CLR avec R11 de 100 kΩ depuis PILOTE. U81, U82 et U83 conservent l’inhibition initiale, l’exigence de relâchement, la mémoire d’autorisation et l’arrêt logiciel STOP_N. R87 rappelle INT à V33. Le premier signal INT peut finir avant la disponibilité du processeur. Le démarrage doit donc rester autonome. Réviser l’interface utilisateur avant tout changement des durées de geste.

**Surface.** Le rectangle du placement isolé descend de 141,03 à 129,61 mm² après déplacement de U84 et suppression de deux passifs. Le cumul des trois empreintes retirées vaut 13,9582 mm² contre 15,0437 mm² pour le seul remplaçant. Le rectangle plus compact tient à la disposition. Aucun gain net de surface d’empreinte sur le PCB complet.

|Périmètre H19 avec verrou H23|TPS3424|MAX16150A|
|---|---:|---:|
|Verrou avec R11, références / poses|14 / 18|12 / 16|
|Verrou, coût pièces USD|2,0121–3,0336|6,7267–9,4526|
|Ac, références / poses|46 / 116|44 / 114|
|B, références / poses|50 / 116|48 / 114|

Le surcoût calculé sur les mêmes extrémités de barème est de 4,71 à 6,42 USD. Le reste de la nomenclature H19 est inchangé, y compris les protections. Les variantes H24 et H25 ne sont pas cumulées. Le budget de 84 pièces de la P1E reste dépassé de 30 pièces sur ce périmètre. Voir les limites de comparaison de [H19](../19-monocarte/README.md).

## 3. LTspice 26.2.1

[144 cas](bouton.csv) issus du banc H23. Aucun modèle fabricant du MAX16150A utilisé. Le délai de qualification vaut 40, 50 ou 60 ms, le maintien forcé 6,4, 8 ou 9,6 s depuis la pression. La fenêtre CLR combine les bornes de 1,6 à 2,4 fois la durée INT de 25,6 à 38,4 ms. Le générateur d’impulsion ajoute environ 1 ms à cette fenêtre. L’entrée CLR est interprétée par niveau après masquage. L’état initial haut est injecté à 1 ms pour étudier une hypothèse défavorable. La fiche demande d’établir l’état initial par PB_IN ou CLR lors de la première alimentation.

Les modes 0 et 2 contournent virtuellement l’armement pour isoler sa contribution, avec OUT initialement bas puis haut. Ces témoins n’assurent pas STOP_N et ne constituent pas une carte simplifiée utilisable. Les modes 1 et 3 conservent l’armement avec les mêmes conditions initiales. Le filtre de la touche, les références de tension et les profils de fuite reprennent les hypothèses H12. Aucun rebond de moins de 600 µs, aucun cycle complet de perte de SYS ni défaut simultané des deux mémoires n’est qualifié ici.

|Scène|Résultat des deux modes protégés, six essais par ligne sauf indication|
|---|---|
|0, pression normale à 800 ms|Six départs|
|1, PG absent|Six coupures après 42 à 93 ms environ. EN est initialement autorisé|
|2 et 3, PG bas pendant 10 ms à 880 et 910 ms|Respectivement quatre et deux défauts ignorés sur six|
|4 et 6, perte à 1,25 s avec ou sans touche maintenue|Douze coupures et aucun retour spontané observé|
|5, pression maintenue après armement|Six premiers départs, extinction forcée après 6,36 à 9,54 s de EN actif|
|7, STOP_N volontaire|Six coupures avant 1,64 s|
|8 à 10, repos, touche déjà bloquée, excursion SYS au repos|Zéro départ avant nouvel appui sur 18 essais. Le témoin sans armement donne 12 départs sur 18|
|11, impulsion PG de 15 µs|Six coupures dans le modèle. Largeur minimale reconnue à confirmer sur composant|

Le niveau à 11,25 s après la pression à 11 s ne prouve un redémarrage que si EN était effectivement bas avant cette pression. L’excursion de SYS à 4,8 V représente une perturbation, sans connexion USB, négociation, chargeur ou batterie modélisés. Les creux de V33 qui ne déclenchent pas PG restent invisibles.

[60 sensibilités CLR](ambigu.csv). Si le niveau bas est pris en compte à la sortie du masquage, les 30 cas testés se terminent avec OUT bas. Si seul un nouveau front est accepté, neuf des quinze défauts intervenant après un départ volontaire laissent EN haut. Les neuf cas correspondants d’état initial haut restent bloqués par ARM, avec OUT encore haut. Ce second comportement est une hypothèse de panne. Vérifier CLR déjà bas sur silicium, y compris après un appui pendant un creux de SYS.

## 4. KiCad et reproduction

Lancer python3 generer.py, puis LTspice -b sur boutonH26.cir et ambiguH26.cir. Normaliser chemins et fins de lignes des journaux, puis lancer python3 controle.py > bilan.txt, python3 kicad.py et python3 impact.py. Le relevé catalogue.csv est conservé pour reproduire le chiffrage.

KiCad 9.0.8, 63 broches contrôlées dans le XML, [ERC](erc.rpt) sans anomalie, [DRC et parité](drc.rpt) sans écart géométrique à 0,15 mm, 40 connexions non routées, code 5. [Six écarts à 0,20 mm](drc-020.rpt) sur U83. Projection temporaire 42 × 19 mm, quatre couches, douze passifs 0402 et 0603. Intégration 3D, routage, DFM complet et essais physiques non effectués sur cette variante rejetée.
