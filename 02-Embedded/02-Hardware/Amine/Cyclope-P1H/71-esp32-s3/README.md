# H71 · Conserver l’ESP32-S3 dans le volume disponible

**Décision du propriétaire du 1er janvier 2027. Conserver impérativement U4 ESP32-S3-WROOM-1-N16R8.** PICO et S3R8 sont archivés comme témoins. Le PICO-1-N8R8 dégage une réserve théorique positive et conserve 8 Mio de PSRAM. Il réduit la flash à 8 Mio, augmente le coût, impose une antenne séparée et change la liaison thermique. Le WROOM-1-N16R8 reste la référence. Aucun changement de composant, de partition, de routage ou de coque appliqué au produit.

[Exigences](exigences.md) · [Encombrement](enveloppe.csv) · [Catalogue JLCPCB](catalogue.csv) · [Brochage](broches.csv) · [AMDEC](AMDEC.csv) · [Reproduction](rejouer.md)

## 1. Comparaison avant intégration

| Option ESP32-S3 | Flash / PSRAM en Mio | Emplacements codés ou provisionnés | Solde estimé | Prix indicatif du calculateur seul |
|---|---|---:|---:|---:|
| WROOM-1-N16R8 C2913202 | 16 / 8 | 120 | −220,31 mm² | 3,57 à 5,45 USD |
| PICO-1-N8R8 C7545129 | 8 / 8 | 131 | +83,04 mm² | 7,33 à 7,52 USD |
| ESP32-S3R8 C2913194 avec flash externe | 16 / 8 | 145 | −71,76 mm² | 2,36 à 3,36 USD hors flash |

Les estimations partent de H68 avec les réservations de [H70](../70-acces-marquage/README.md). La référence conserve son contour H20. Les deux autres variantes profitent aussi d’une extension supérieure à la place de l’antenne du WROOM. Le gain combine donc changement de contour et intégration du calculateur. Un solde positif ne garantit ni le placement des 31 points de test, ni le routage, ni la lisibilité après montage. Ces options restent plus chargées que la P1E de 84 pièces. Les variantes H66 de commande du courant USB restent à départager.

- [PICO-1, tableaux 1-1, 2-1 et figure 5-1](https://documentation.espressif.com/esp32-s3-pico-1_datasheet_en.pdf). Le SiP intègre le quartz, la flash et la PSRAM. Réserver 9 × 9 mm pour le boîtier de 7 × 7 mm et son accès, six passifs d’adaptation côté circuit et antenne, trois condensateurs locaux 0402 et un réservoir 0805, ainsi que 20 mm² pour le guide RF. L’antenne occupe la zone dédiée. Les onze inscriptions supplémentaires prennent 4 mm² chacune par hypothèse. Les valeurs d’adaptation seront mesurées. Aucun gain compté en retirant C21 ou C22 et aucune protection supprimée.
- [ESP32-S3R8, tableau 1-1](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf). Ajouter par prudence 7 × 8 mm pour la flash, 5 × 4 mm pour le quartz, douze passifs 0402 et quatorze inscriptions. Les [recommandations Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html) demandent notamment de traiter alimentation, réseau d’adaptation, horloge et flash. La GD25Q128EWIGR C2982923 et le quartz X322540MPB4SI C9010 sont des candidats de catalogue à vérifier, pour 1,40 à 3,43 USD cumulés. La compatibilité de démarrage, les charges du quartz et le fonctionnement simultané des mémoires restent à démontrer.
- [MINI-1](https://documentation.espressif.com/esp32-s3-mini-1_mini-1u_datasheet_en.pdf). N4R2 réduit la PSRAM à 2 Mio et la flash à 4 Mio. N8 ne comporte pas la PSRAM requise. Écarter ces deux variantes pour la comparaison à capacité PSRAM constante.

La [consultation JLCPCB](catalogue.csv) confirme les références et prix au moment du relevé. À ces montants ajouter notamment l’antenne C7450310 de 0,67 à 1,25 USD et les passifs. Les autres antennes C127629 et C293767 sont disponibles et moins chères, mais leurs volumes de dégagement et leur adaptation demandent leur propre étude. C17531353 était indisponible. Les montants excluent la qualification RF et l’assemblage.

## 2. Broches et logiciel

Le [contrôle des 33 GPIO](broches.csv) rapproche le témoin P1E et le tableau physique PICO. GPIO35 à 37 restent indisponibles avec la PSRAM octale, tout comme GPIO33 et 34. GPIO19 et 20 utilisent les plages 25 et 26, GPIO47 et 48 les plages 37 et 36. Le bus caméra conserve GPIO14 et 21, RESETB et PWDN utilisent 12 et 13, MCLK reste sur 11. GPIO1 est alloué à IRQ AXP, GPIO44 à B2 avec configuration de maintenance H54. GPIO39, 41 et 42 sont des commandes logiques. La mesure des rails caméra reste à résoudre séparément. Prévoir aussi la concurrence des broches JTAG avec les commandes caméra et la LED. La correspondance des broches ne démontre ni les niveaux à froid ni l’isolation hors alimentation.

La [compilation du logiciel ESP32CAMSW](images.csv) au commit 756007d9 avec Arduino-ESP32 4.0.0 donne une application de 1 269 472 octets sur chaque cible. Le fichier 16 Mio a été réassemblé avec esptool 5.3.1 après saturation du répertoire temporaire pendant le remplissage de fin d’image. Le script contrôle les octets du chargeur, de la table et de l’application aux adresses attendues. Aucune écriture matérielle.

Les deux configurations Arduino sélectionnent initialement la même table de 4 Mio. Marge réelle de 41 248 octets par application. Le fichier sdkconfig copié dans le répertoire de compilation annonce une PSRAM Quad. La dépendance du compilateur et la carte de liens renvoient à qio_opi avec CONFIG_SPIRAM_MODE_OCT. L’en-tête du chargeur et celui de l’application annoncent bien 8 ou 16 Mio, mais la configuration précompilée contient encore CONFIG_ESPTOOLPY_FLASHSIZE_16MB pour les deux. Vérifier la capacité détectée, le mode de la PSRAM, le retour arrière et les accès de fin de flash sur cible.

Le cœur active la sauvegarde de plantage. La [table H52](../52-maintenance/partitions.csv) ne lui réservait aucune partition. Les [trois assemblages hors cible](assemblage.csv) conservent les tailles NVS, otadata, journal et critical. Ils réservent 256 Kio au diagnostic, à dimensionner selon le nombre de tâches et leurs piles.

| Table d’essai | Taille de chaque application | Marge actuelle par image | SPIFFS | Libre en fin de mémoire |
|---|---:|---:|---:|---:|
| [16 Mio diagnostic](diagnostic16.csv) | 6 Mio | 5 021 984 octets | 1 441 792 octets | 1 875 968 octets |
| [8 Mio complète](complet8.csv) | 2,875 Mio | 1 745 184 octets | 1 441 792 octets | 40 960 octets |
| [8 Mio diagnostic](diagnostic8.csv) | 3,5 Mio | 2 400 544 octets | absent | 172 032 octets |

Préférer la table complète pour le premier essai 8 Mio afin de garder SPIFFS. Aucun appel à ce système de fichiers trouvé dans le fichier principal. L’outil ESP-IDF 5.4.2 puis le générateur du cœur Arduino produisent les mêmes empreintes de tables. L’assemblage vérifie la disposition binaire avec le logiciel existant. Il reste à compiler le logiciel final avec sa table, tester son image signée et les coupures pendant mise à jour. Ne jamais substituer ces tables par OTA sur un appareil déjà configuré. Le journal change d’adresse entre variantes. Protéger les données de débogage avant tout export.

## 3. Implantation et antenne

La [fiche Johanson, page 3](https://www.johansontechnology.com/docs/3791/Antenna-2450AT18D0100001E-Rev5.0.pdf) réserve 4 × 6 mm sans plan de masse sur toutes les couches, sur un véhicule d’essai de 40 × 20 mm. La variante conserve le rectangle 42 × 19 mm et remplace le décrochement inférieur par une extension locale entre X = 19 et 37 jusqu’à Z = 12,5 mm. Surface de carte de 897 mm² et hauteur totale de 24,5 mm. Le boîtier reste inchangé. Le dégagement couvre X = 29 à 33 et Z = 6 à 12,5, retrait de bord inclus. Maintenir une masse continue ailleurs et une référence sous la ligne coplanaire jusqu’au point d’alimentation.

Les deux lectures de [Cyclope-P1](Cyclope-P1.csv) et de la [coupe RFQ](Integration.csv) sont identiques sur les objets testés. Jeu nominal au chant de 1 mm, réduit à 0,8 mm avec 0,2 mm d’écart du bord. Jeu minimal antenne–diffuseur de 5,59 mm sur les volumes modélisés. Ces distances ne prouvent pas la qualité radio. Les géométries restent à vérifier avec les actionneurs, joints, retenues et les tolérances cumulées.

Dans [l’étude KiCad](gardes.csv), D7 et D8 empiètent chacune de 0,581 mm² sur la réservation RF initiale. En décalant les TVS à Z = 5,15, il reste 0,275 mm vers ces deux pièces et 0,175 mm vers SW2 et SW3. La [vérification DRC](drc.csv) identifie deux plages d’antenne en faute au bord. Le retrait nominal de 0,50 mm élimine les deux violations sans changer les règles. Le déplacement vis-à-vis du dessin Johanson demande une nouvelle caractérisation. Les 197 liaisons ouvertes sont celles de la projection sans routage. Les 57 plages de calcul et les quatre plages d’antenne sont des gabarits géométriques sans réseau. Aucun ERC ou contrôle de parité du PICO ne peut être revendiqué. Conserver cette variante en étude avant schéma.

Les [27 essais LTspice](radio.csv) utilisent une ligne idéale de 50 Ω et des charges complexes hypothétiques. Sur 2 402 à 2 480 MHz, 14 cas respectent le critère interne de −10 dB. Écart maximal de 0,00047 dB avec le calcul des impédances complexes. Aucune déduction de portée ou d’efficacité. Refaire le calcul du guide sur [l’empilage JLCPCB choisi](https://jlcpcb.com/impedance), puis mesurer au VNA et en débit réel avec les deux orientations du produit. Garder la piste RF sans via, le retour local et les vias de masse nécessaires selon le [guide Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html).

## 4. Alimentation et thermique

Le [banc d’alimentation](alimentation.csv) utilise les 350 mA de crête Wi-Fi du PICO à 3,3 V et 25 °C comme échelon et ajoute 10 à 40 mA de sollicitation mémoire par prudence. Le courant radio publié peut déjà intégrer des accès mémoire. Résistance interne typique de 14 Ω selon le tableau 3-3. La fiche demande de conserver une alimentation RTC supérieure au minimum mémoire augmenté de la chute interne. Les valeurs minimales retenues pour les essais sont des hypothèses.

Les 72 essais donnent un minimum de 3,031 V au rail RTC et 2,471 V à la mémoire. Avec un seuil hypothétique de 2,70 V, 57 cas passent. Avec 3,00 V, 24 passent. Le modèle de source imposée ne simule ni toute la boucle TPS63802 ni la batterie. Le processus LTspice s’est terminé anormalement après écriture du journal complet. Les 72 combinaisons uniques, les cinq mesures par cas et les chutes statiques sont vérifiées dans le journal conservé. Aucun résultat de qualification constructeur.

Les [27 chaînes de cotes](contact.csv) du PICO laissent au nominal 3,29 mm entre composant et plaque contre un pad historique de 1,10 mm. Un bossage aluminium de 1,9 mm associé à une interface isolante de 1,8 mm donnerait entre 8,9 et 36,7 % de compression selon les hypothèses. Vérifier les efforts sur le LGA, l’isolation, la pression, la planéité et la résistance au vieillissement avant tout choix.

Les [60 calculs thermiques](temperatures.csv) conservent le réseau H20 et ses puissances pour isoler l’effet du contact. En mode porté A à 35 °C après deux heures, le bossage donne 42,83 °C au nœud peau et 44,26 °C au nœud cellule. Avec le pad initial et le vide résiduel, on obtient 43,56 et 44,96 °C. La capacité thermique et la diffusion du nouveau boîtier restent à recaler. Ces températures ne valident pas le port sur la peau. La gestion thermique et les mesures de sécurité restent ouvertes.
