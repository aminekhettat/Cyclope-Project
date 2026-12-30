# Cyclope P1E, étude quatre couches

Ouvrir P1A.kicad_pro, nom technique conservé. Ne pas fabriquer ni mettre sous tension. Les dix alertes électriques U1 restent ouvertes, comme dans la P1D. Vérifier la configuration au démarrage, avant toute programmation.

## USB

U2 TPS259474LRPWR, JLCPCB C2864845. Seule cette ligne du catalogue est actualisée. PG et PGTH laissés libres comme dans les conditions de mesure TI. Vérifier cet usage avec TI. ITIMER ouvert pour la réponse la plus rapide. R3 de 2,55 kΩ donne 1,307 A nominal. Disjoncteur après la rampe, pas de garantie de plafonnement instantané. Vérifier la pointe de démarrage et le plafond du port. Une source trop faible peut se mettre en protection avant U2. Le registre 16h de l’AXP démarre à 1,5 A.

Pont de surtension conservé, coupure nominale 5,376 V, retour 4,883 V. Retirer la source en défaut et vérifier le retour à zéro avant de rebrancher une source conforme. Les 24 cas USB.cir couvrent charge normale, surcharge, court-circuit et excursion 5,7 V sur deux résistances de câble et trois couples de seuils. Les 6 témoins restent alimentés, les 12 défauts de courant déclenchent le verrou idéal et 5 des 6 retours de surtension restent coupés. La simulation impose une mémorisation simplifiée. Elle ne modélise ni le nouvel essai rapide après environ 30 µs décrit en 7.3.5.4, ni l’échauffement, ni les inductances et délais de surtension. Les pics calculés ne dimensionnent pas la carte. Vérifier sur banc limité sans cellule, à l’entrée et en sortie, TP10, TP11, TP13 et TP5. D5 avant U2 reste exposée aux surtensions continues. Un défaut alimenté par la batterie requiert une protection distincte. Valider aussi les défauts présents dès l’insertion.

https://www.ti.com/lit/ds/symlink/tps25947.pdf

## Caméra, variante simulée seulement

Le routage conserve les ALDO de P1D. Deux régulateurs linéaires indépendants commandés depuis le 3,3 V sont simulés pour VIO et V28. Le cœur conserve son alimentation 1,5 V. Garder la séquence VIO puis analogique puis cœur, entrées isolées pendant les transitions. Ne pas mettre les LDO en parallèle avec les ALDO. Résoudre la contradiction 1,8 ou 2,8 V des E/S du module avant choix des régulateurs et de l’adaptation des signaux. ALDO4 commande U3, ne pas reboucler son alimentation sur la sortie U3.

360 essais comportementaux de 40 ms, batterie de 2,8 à 4,2 V, de −10 à 55 °C. Minima analogique 2,791 V, VIO 2,798 V. Le minimum batterie de 2,466 V est un cas de stress à exclure en usage. Aucun modèle de protection du pack. Modèle USB de P1D conservé pour isoler l’effet caméra. Pas de validation combinée. Vérifier TP14 à TP16 sous acquisition et radio, batterie faible et retrait USB.

## Routage

171 vias contre 207. Un seul via en pastille sur la semelle U1.41, proche de D3.2 au dos. Demander remplissage époxy et métallisation de surface avec confirmation des fichiers. Vérifier le transfert thermique U1 et le retour ESD. Diamètre 0,4 mm, perçage 0,2 mm. Faire contrôler empilage et impédance USB. Les sommes de résistances sur toutes les branches BAT et VSYS passent de 86 et 99 à 133 et 139 mΩ. Ces sommes ne représentent pas la chute réelle. Valider notamment les étranglements à 0,13 mm sur USB5 et V33 avant fabrication.

https://jlcpcb.com/help/article/pcb-via-covering
https://jlcpcb.com/capabilities/pcb-capabilities
