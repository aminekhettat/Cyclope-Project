# Cyclope P1E – bancs LTspice sous Wine

Étude de variante sans modification du PCB. La P1E routée utilise encore les ALDO de l’AXP2101. Les TLV755P sont des candidats externes à ajouter avec leurs condensateurs, commandes et éventuels adaptateurs de niveaux. Ne jamais réunir leurs sorties à celles des ALDO.

## Courant

Le module ESP32-S3-WROOM-1-N16R8 annonce 355 mA dans un mode Wi-Fi et recommande une alimentation capable de fournir au moins 500 mA. Ce dernier chiffre ne constitue pas un maximum de consommation. Le module IADIY DCM3M120M7 annonce 98 mA en fonctionnement. Le banc retient la répartition indicative analogique, E/S et cœur de 28, 6 et 64 mA du capteur avec DVDD externe et VIO de 2,8 V. Même enveloppe imposée à 1,8 V pour comparer. Pointe majorée à 44, 10 et 96 mA, LED et petits consommateurs sur 3,3 V représentés par 2 mA. Les profils 500 et 760 mA sont des hypothèses de dimensionnement et de stress.

Le tableau Batterie/courant.csv applique l’équation 2 de TI à 2,3 V, rendement 85 %, inductance 376 nH et fréquence supposée 1,4 MHz. Hypothèses de sensibilité, hors température et saturation. La saturation de 4 A et le courant nominal de 3,1 A proviennent du catalogue JLCPCB C882980. Vérifier la courbe réelle de L1 sous polarisation. TI indique 2 A avec au moins 2,3 V à l’entrée pour une sortie de 3,3 V. Les pointes de la bobine et le courant continu de sortie sont distincts.

## Bancs Batterie, 36 calculs

LTspice 26.2.1. Trois bibliothèques TI de LDO. Broches internes renommées pour éviter les conflits de définitions. USB, batterie, AXP et TPS63802 modélisés par leurs lois moyennes. Profils 1 et 3 avec résistance du trajet batterie de 510 ou 320 mΩ et rendement de 85 ou 90 %, puis 40 mΩ vers le convertisseur. Ce sont des hypothèses, sans simulation de coupure du pack. Courant supplémentaire de 30 mA sur VSYS. Pas de recharge. Sortie VCPU après 45 mΩ. Relecture par analyse.py dans Batterie. Dans resultats.csv, temps en secondes, courant en A et tensions en V. La colonne vbat_avg désigne VIN du convertisseur. usbmin concerne le banc avec TVS seulement.

- MoyDeux, TLV75528P séparés pour VIO et AVDD. Cœur sur ALDO3 équivalent. Huit cas.
- MoyTroisIO, TLV75518P, TLV75528P et TLV75515P. Huit cas.
- MoyStress, trois LDO, E/S 2,8 V, ESP à 760 mA et capacité de sortie réduite. Huit cas.
- MoySevere18, même stress avec E/S de 1,8 V. Huit cas.
- MoyAvecTVS, trois LDO, E/S 2,8 V et TPD1E10B06 sur USB. Quatre cas. Le courant de démarrage et le verrouillage de l’eFuse ne sont pas validés par ce banc.

Commandes E/S à 0,51 ms, analogique à 1,11 ms et cœur à 1,71 ms. Charge caméra à 7,47 ms, USB retiré entre 7,62 et 7,67 ms. Contrôle du plateau après décharge des condensateurs entre 8,3 et 8,5 ms. Chronologie électrique condensée. Pour le firmware respecter aussi PWDN, RESETB et les délais de démarrage avant les transactions. Les modèles TI omettent certains effets thermiques, le bruit et des courants de repos. Aucune valeur maximale garantie du produit complet.

## Sources

https://www.ti.com/lit/zip/slvmcx1c
https://www.ti.com/lit/zip/sbvm820
https://www.ti.com/lit/zip/sbvm828
https://www.ti.com/lit/zip/sbvm840
https://www.ti.com/lit/zip/slvmea8
https://www.ti.com/lit/ds/symlink/tps63802.pdf
https://www.iadiy.com/dvp-esp32-camera-module-ov3660
https://jlcpcb.com/partdetail/C882980

## Résistance admissible

Le dossier Marge contient 33 essais complémentaires à 27 °C sous 912 mA avec trois TLV755P et un rendement fixé à 85 %. La résistance balayée inclut cellule, protection, connectique et trajet AXP. Ajouter les 40 mΩ de liaison au convertisseur. Pour une batterie à vide de 3,0 V, la tension minimale à l’entrée du TPS63802 est de 2,330 V à 400 mΩ et de 2,297 V à 415 mΩ. Pour 3,2 V, on relève 2,379 V à 510 mΩ et 2,283 V à 550 mΩ. Le seuil de 2,3 V correspond au domaine annoncé pour 2 A. Le franchir ne signifie pas que le régulateur s’arrête. Le modèle moyen force la régulation tant que sa loi le permet et ne prouve donc pas le maintien du 3,3 V.

## Transitoires au niveau des commutateurs

Dans Commutation et Basse, Pointe.cir applique une rampe de 4,7 V vers 2,65 V ou 2,095 V avant 30 mΩ. Le profil de charge total passe de 65 à 455 puis 912 mA et redescend à 217 mA. Les condensateurs de sortie et de distribution sont regroupés en 40 µF. La bobine est représentée par 470 nH et 40 mΩ sans saturation. Le modèle PSpice TI du TPS63802 a été adapté pour LTspice au niveau de la logique XNOR. LTspice avertit que le coefficient d’émission de certaines diodes internes est faible, avec un risque numérique. Le modèle n’a pas été étalonné sur carte.

chaine.py reprend le minimum des échantillons de sortie par tranche de 100 ns à partir de 500 µs. Aval.cir applique cette forme d’onde après un démarrage et un séquencement séparés. Les deux simulations sont couplées dans un seul sens. Le courant instantané de recharge des capacités du banc Aval ne revient pas dans Pointe. La moyenne sur le plateau est plus représentative que ces pointes de rejeu. Les résultats du banc Aval ne couvrent pas la surtension de démarrage, à lire dans Pointe.log.

## Validation à prévoir

Confirmer la tension des E/S et le brochage exact de la nappe IADIY avant de choisir entre 1,8 et 2,8 V. À 1,8 V, prévoir une adaptation pour les signaux incompatibles avec les GPIO de 3,3 V. Contrôler aussi les seuils à 2,8 V. Vérifier les tensions du cœur et la configuration de son régulateur interne. Le démarrage du convertisseur doit rester indépendant des sorties qu’il alimente.

Mesurer sur carte VIN, 3,3 V au module, sorties des LDO, courant batterie et courant de bobine pendant émission radio et acquisition simultanées, au débranchement USB et au démarrage. Refaire à froid, à chaud et sur pack vieilli. Vérifier le seuil de coupure et le réarmement du pack, les limites de courant du chemin AXP, la tenue thermique et le risque de réinitialisation. La température des calculs est nominale. Le modèle chiffré du TPS259474L n’est pas utilisé. Aucun résultat de qualification du produit ne peut être déduit de ces seuls essais.

Pour reproduire, lancer LTspice en mode -b sur les fichiers .cir depuis chaque dossier. Dans Commutation et Basse, exécuter Pointe.cir, puis python3 chaine.py, puis Aval.cir. Dans Marge et Batterie, python3 analyse.py reconstruit resultats.csv après simulation.

## Verdict des essais

Avec trois LDO et 500 mA réservés à l’ESP, la charge est de 652 mA. Le cas le plus défavorable du banc MoyTroisIO donne 2,414 V au convertisseur et 1,068 A côté batterie. À 912 mA, la même batterie simulée à vide à 3 V avec 510 mΩ puis 40 mΩ de liaison demande 1,731 A et laisse 2,049 V à l’entrée. Éviter la pleine charge dans cette zone tant que le pack et le chemin réel ne sont pas caractérisés.

Les deux simulations à découpage donnent 3,461 V au démarrage puis un minimum de 3,168 V lors de la montée en courant. La simulation Basse descend à 2,029 V en entrée et monte à 3,483 V en sortie pendant le transitoire. Le maximum de L1 atteint 2,714 A au démarrage. Avec une réserve de 20 %, cela représente 3,257 A contre 4 A de saturation annoncée. Confirmer à chaud. Le journal Basse/Pointe.log est incomplet. Les mesures RAW dans synthese.txt sont calculées par synthese.py depuis les courbes qui atteignent 659 µs. Les essais interrompus antérieurs sont exclus.

Après rejeu, les minima communs atteignent 3,138 V au module, 2,805 V analogique, 1,805 V E/S et 1,495 V cœur. Le minimum intervient avant la divergence des deux rampes. La moyenne sur la pointe varie de 922 à 925 mA. La pointe brève de rejeu atteint 1,645 A avec les capacités du réseau de distribution. Elle dépend du découpage de la forme d’onde et ne constitue pas un courant mesuré sur carte. La tenue dans ces cas simulés est encourageante. La marge en tension et en courant n’est pas garantie pour tous les lots, températures, profils de charge et batteries.
