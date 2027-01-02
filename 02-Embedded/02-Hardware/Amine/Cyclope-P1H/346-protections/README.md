# H346 · Protections et détrompage sur H333

Les scripts travaillent sur la [carte remplie](../333-angle/Correction/Cyclope.kicad_pcb) et sur H227 en lecture seule. Utiliser `bash recalcul.sh` en environnement jetable avec la garde CPU. Le calcul des chemins reprend les polygones de [H335](../335-boucles/README.md). Le retour de D1 à D5 se termine sur une masse de la même rangée du connecteur et celui de D6 à D8 sur la masse de l’interrupteur associé. La longueur sur la première face s’arrête au premier changement de couche ou au contact de destination. Elle ne modélise pas le générateur, le blindage ni la distribution du courant ESD.

## Essais à prévoir

Le plan système [H49](../49-specification/README.md) fixe les objectifs ±8 kV au contact et ±15 kV dans l’air sur les points applicables. Suivre la méthode [IEC 61000-4-2:2025](https://webstore.iec.ch/en/publication/68954), après confirmation de l’édition applicable au produit. Couvrir les deux polarités, les décharges directes et indirectes, le port, les touches, les joints et les parties métalliques accessibles, produit en veille, charge et capture. Relever les erreurs du bus, resets et journaux, surveiller les tensions et vérifier l’absence de réveil et de redémarrage dangereux après incident. Aucun résultat de conformité IEC n’est revendiqué.

Le [TPS25947, pages 9, 11 et 30](https://www.ti.com/lit/ds/symlink/tps25947.pdf) fournit les seuils et courants de fuite du calcul, et la relation de pente typique. Le modèle additionne les signes défavorables de fuite et de dispersion indépendante des deux résistances, à ±0,1 % nominal puis ±0,30, ±0,35, ±0,40 et ±0,50 % en sensibilité. La capacité C36 est directement sur USB5. La rampe de U2 ne limite pas son appel initial. La rampe de C4 est un calcul séparé à charge passive. Reprendre les [contrôles H82](../82-entree/essais.csv) pour l’insertion à 5 V, les rebonds et les retours avec les câbles de production. Garder la cible sans PD.

## Résultats

La [correspondance des 24 broches](Orientation.csv) suit le rang module égal à 25 moins le numéro J2 selon le témoin H117. Zéro différence logique dans ce sens. Un raccordement droit change 22 fonctions, dont GND en J2.10 et DVDD en J2.15. Bloquer toute alimentation avant contrôle du détrompage et de la continuité sur la référence effectivement livrée.

Les [treize chemins](Protections.csv) montrent un retour D6 vers SW1 raccourci de 3,45 à 1,93 mm. Sur D5 vers J1.A9 et B4, le retour augmente de 0,224 mm à 11,81 mm. D8 reste à 11,10 mm de SW3 à l’aller. Examiner la tension résiduelle au circuit protégé et le retour par le châssis. Une longueur seule ne qualifie pas la protection.

Sur [320 combinaisons](Seuils.csv), les 32 comparaisons H79 concordent à moins de 0,3 µV. Cette concordance vérifie le calcul des seuils. À ±0,35 % sur les résistances, la coupure haute s’étend de 5,268 à 5,512 V, la reprise de 4,791 à 5,030 V. Avec la garde de 5,5 V, il manque 12,4 mV en limite haute. Un retour à 5 V ne garantit pas la reprise après surtension. Le seuil bas descendant varie de 3,734 à 3,917 V. Confirmer les tolérances en température et le comportement dynamique avant de retenir le pont.

La [rampe](Rampe.csv) à 3 300 pF et 10 µF demande 6,06 mA sur 8,25 ms pour C4 seule. Ajouter les charges réelles et mesurer séparément l’appel de C36, les retours batterie et la coupure sur court-circuit. Voir [risques](AMDEC.csv).
