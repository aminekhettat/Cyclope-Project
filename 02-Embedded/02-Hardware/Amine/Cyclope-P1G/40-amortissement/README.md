# 40 · Amortissement à la sortie du traducteur

**Variante à mesurer, fabrication suspendue.** Les trois résistances améliorent les fronts simulés. Le routage introduit aussi un point de mesure batterie ouvert et éloigne C203 de U202. Conserver le [lot 39](../39-commandes/README.md) pour comparaison.

## Ce qui change

Dans [KiCad](KiCad/Serie/Principal.kicad_pro), ouvrir la feuille 07. Les sorties de U302 attaquent désormais les entrées de l’ESP32-S3 à travers trois résistances de 22 Ω ±1 % au format 0402. La piste courte avant la résistance compte aussi dans la simulation.

|Signal|Départ|Résistance|GPIO|Avant en mm|Après en mm, vias inclus|
|---|---|---|---:|---:|---:|
|PCLK|U302.2|R315|8|1,366|6,923|
|VSYNC|U302.3|R316|10|1,362|12,836|
|HREF|U302.4|R317|9|1,611|9,531|

Voir les [16 affectations](interfaces.csv), la [nomenclature de la carte](nomenclature.csv) et les [achats des trois cartes](ensemble.csv). La référence [C25092](https://jlcpcb.com/partdetail/C25092) passe de deux à cinq positions. Le [relevé JLCPCB](catalogue.csv) indique une disponibilité lors de la consultation, à reconfirmer au devis. Les deux références DQN du relevé sont des alternatives examinées et écartées. La [fiche TI, tableau 4-1](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) impose un autre brochage et une plage thermique centrale. Le TLV75528PDBVR existant tient après déplacement.

## Vérification électrique

[ERC](Serie-erc.rpt) et [DRC](Serie-drc.rpt) sous KiCad 9.0.8 donnent zéro violation géométrique, zéro écart de parité et 34 connexions ouvertes. TP12 reste isolé du pack. Ne pas s’en servir pour conclure à l’absence de tension. CVS, CHS, STOP et VBUS figurent encore parmi les [réseaux à reprendre](reseaux.csv). Le contrôle d’isolement de la carte est indépendant du nombre de trajets trouvés par le routeur.

Le banc [fronts40](fronts40.cir) place la résistance entre deux lignes idéales calculées à 6 ps/mm. Il croise deux temps de transition, deux charges, deux impédances de sortie et deux impédances de piste comme au lot 39. La fenêtre de tri de −0,3 à 3,6 V est un choix de revue. Les [résultats](fronts40.csv) couvrent les trois récepteurs.

|Résistance|Hors fenêtre|Minimum en V|Maximum en V|Retard maximal à mi-tension en ns|
|---|---:|---:|---:|---:|
|1 mΩ, témoin|7/48|−0,791|4,091|0,565|
|21,78 Ω|0/48|−0,105|3,405|0,789|
|22,22 Ω|0/48|−0,098|3,398|0,793|
|33 Ω théorique|0/48|−0,001|3,301|0,892|

Retenir 22 Ω pour essai limite le retard et réutilise la nomenclature USB. Vérifier avec les seuils garantis et les caractéristiques réelles du pilote. Le modèle sans discontinuités de vias ni couplage ne clôture pas IN7. Le [banc de chronologie](donnees40.csv) utilise séparément une horloge RC à 62 Ω. Les 216 cas donnent au minimum 7,361 ns avant le front et 6,369 ns après. Le second intervalle diminue de 0,768 ns par rapport au lot 39.

## Effet sur les alimentations et le boîtier

Le [calcul AVDD](analogique40.csv) compare la référence du lot 35 au trajet U203 vers J2 de 17,77 mm et quatre vias. Sur les 32 cas, la chute maximale passe de 5,36 à 6,25 mV. La tension minimale calculée de 2,757 V dépend d’une source à 2,772 V, d’une résistance de sortie de 150 mΩ et d’une charge limitée à 56 mA. Cette approximation ignore les boucles de régulation et la nappe.

La [distance directe entre centres de pastilles](decouplage.csv) passe de 4,86 à 1,48 mm pour C205 et de 2,19 à 3,88 mm pour C203. Vérifier la boucle de retour et rapprocher C203. Le chemin réel de C205 inclut deux vias. TP5 et TP15 gardent un cuivre de 0,60 mm avec un rayon de cour de 0,45 mm au lieu de 0,57 mm. Vérifier l’accès de la pointe. Les [266 vias](vias.csv) dont 52 en plage demandent toujours la qualification du remplissage IN8.

[Blender](Cyclope-Serie.blend) reprend les 160 empreintes dans la coque du lot 24. Le seul [contact de surfaces](contacts.csv) relevé est U4 contre la réserve du pad thermique. Les hauteurs restent estimées. Il manque la fiche câblée, les tolérances, la tenue vibratoire et les essais thermiques en enveloppe fermée.

## Rejouer

1. Depuis ce dossier, exécuter `bash rejouer.sh "$(mktemp -d)"` avec KiCad 9, pcbnew, g++ et Shapely. Le script applique la variante au lot 39 sur une copie et compare le cuivre ajouté à Serie.txt.
2. Lancer successivement avec python3 les fichiers controle.py, mesurer.py, decouplage.py et modele.py. Exécuter les trois .cir avec LTspice 26.2.1 en mode batch puis lancer `python3 essais.py`.
3. Lancer `python3 enveloppes.py` et `blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py`. Inspecter également les volumes entièrement inclus qui peuvent échapper au test de surfaces.
