# H148 · Critères de la copie de convergence

Conserver le schéma H147, le contour H72, les protections et les 11 voies vidéo. Libérer la zone de TP3 près de U601 sans dégrader les accès de sonde ni créer de nouvelle ouverture. Vérifier la programmation sur carte vierge et le démarrage normal après retrait de la sonde BOOT.

| Allocation | Preuve requise avant validation du produit | État H147 |
|---|---|---|
| HW F1–F2 | USB 5 V sans PD, démarrage sur carte vierge, ESD, appel de courant, protection, recharge seule et reprise | Continuité partielle du système, essais électriques requis |
| HW F3–F4 | AXP2101, commutation des rails, absence de retour, séquence et temps de capture de l’OV3660 | DVP et trois validations raccordés, RESETB continu, PWDN raccordé au drain de Q2, GPIO13 raccordé à Q2.2, SCCB continu, GPIO12 relié à R110 mais U110.3 isolé |
| HW et firmware F5–F7 | Veille profonde, appui long, bouton coincé, reprise après défaut, trois boutons et remontée des erreurs | Interdit de conclure sur un réseau ouvert |
| CAO F8 | Accès J2 et J3 sans retourner la carte, antenne, étanchéité, pince, vibrations, chaleur et 50 g au pire cas | Jeux nominaux seulement, masse hors cible |
| Intégration F9 | Tous les repères lisibles et points de test accessibles | Repères présents, accès physique à qualifier |

Un DRC géométrique propre ne suffit pas. Exiger zéro connexion ouverte, les essais fonctionnels, la qualification mécanique et la revue des risques avant fabrication. Toute dérogation reste soumise au propriétaire.

## Interface AXP2101

HW doit confirmer que le lot tolère les rappels de 2,2 kΩ vers V33 en fonctionnement, au reset et lorsque les alimentations sont déséquilibrées. Mesurer les fronts aux deux extrémités, avec le gabarit puis sans celui-ci. Firmware doit démarrer les essais à 100 kHz après validation électrique et traiter les absences d’acquittement sans activer la caméra. Le passage à 400 kHz reste conditionné aux mesures et à la spécification du lot. CAO doit vérifier le dégagement de la pointe au nouveau TP17 et au TP1 sur produit assemblé.

## AL1 · Contrôle avant activation

Le firmware contrôle ADC_IO avant de valider EN_IO. Si la tension sort de sa plage ou si le délai expire, garder la caméra isolée et journaliser le défaut. HW doit établir ces seuils avec les tolérances du pont, de la référence et de la conversion, les transitoires, le retour de masse et la chute dans U151. Comparer à l’oscilloscope U1.18, R35.1, TP22, U151.1 et DOVDD à J2 en démarrage, charge maximale, arrêt et défaut. La mesure amont ne prouve ni la stabilité aval ni l’absence de retour hors tension.

## AL2 et alimentation du cœur

HW contrôle U1.19, R36.1, TP23, U152.1 et J2.21 pendant la montée puis sous charge. Le firmware doit inhiber EN_A si ADC_A est hors plage et maintenir le capteur en reset en cas de défaut. Vérifier l’état de GPIO3 pendant le démarrage avant de s’appuyer sur ADC_A. Mesurer DVDD sur J2.15 avec l’entrée d’U153 au minimum. Déterminer le courant simultané de la caméra et des traducteurs puis vérifier tous les cas de coupure de rail. La CAO doit garantir un accès à TP22, TP23 et aux points aval sans solliciter la nappe. Le logiciel mobile doit pouvoir récupérer le diagnostic de défaut conservé localement.

## Autorisation du cœur DVDD

HW vérifie la commande d’U153, la remise à zéro d’U601 et la logique de coupure U109 sur le même réseau EN_CORE. Contrôler le cas V33 présent et DOVDD absent, le démarrage sans firmware, le reset, la perte d’alimentation et le débranchement de la nappe. Mesurer simultanément TP29, TP16 et RESETB. Vérifier les niveaux garantis et les fronts à chaque récepteur. Interdire toute validation de la séquence si une commande ou une entrée reste flottante.

Le firmware assure un état inactif de GPIO39, GPIO40 et GPIO41 avant de demander les rails. Il doit retirer les demandes lors d’un défaut et conserver le diagnostic. Tester la transition depuis un débogueur, la veille profonde et le redémarrage après défaut. L’équipe d’intégration actualise le gabarit pour TP1 et confirme le contact sur TP4 et TP29. R33 reste non montée par défaut.

## Requête analogique de la caméra

HW doit vérifier REQ_A sur U301.4 pendant les transitions de REQ_D, REQ_IO et du bus USB. Rechercher une impulsion non commandée sur EN_A, en particulier lorsque GPIO40 est en haute impédance. Valider les seuils et délais avec le lot prévu. Le firmware maintient les trois requêtes inactives durant la configuration et vérifie ADC_A avant toute autorisation analogique. Tester une coupure pendant le démarrage et journaliser le défaut.

Le gabarit d’intégration doit viser TP4 au nouveau centre KiCad X = 78,65 mm, Y = 76,40 mm au dos. Vérifier la pointe avec le verrou et la nappe montés. Contrôler le masque sous R152 et les deux vias voisins. Reprendre le routage différentiel USB avant qualification.

## Commutation analogique et cœur

Mesurer EN_A à U152.3 et EN_CORE à U153.3 avec des sondes à faible capacité. Tester les deux sens de couplage, fronts montants et descendants, mise sous tension, reset, veille et alimentation partielle. Relever les pics, leur durée, les tensions AVDD et DVDD et tout démarrage parasite. Exiger les marges aux seuils garantis des lots retenus et l’absence de commutation sans commande. Vérifier la réaction du firmware et la journalisation. Reprendre le placement si les marges restent insuffisantes.

Relever PCLK, HREF, VSYNC et les huit données au récepteur avec la nappe de série. Vérifier les temps d’établissement et de maintien au débit cible. Les seules longueurs du PCB ne peuvent valider la capture.

## Pont V33 de H134

Contrôler le raccord B.Cu au test de continuité, puis mesurer les chutes aux extrémités, à C113 et aux traducteurs pendant capture et émission radio. Valider les seuils sur toute la gamme de température et de charge. Le firmware doit inhiber la capture et signaler toute erreur de démarrage détectable.

## Réinitialisation commune H135

HW vérifie la tension de RESETB à J2.19, TP26 et aux trois broches OE avec la nappe et le module définitifs, pour les extrêmes de tension, capacité et température. Exiger les seuils garantis et les temps de transition admissibles des quatre récepteurs pendant les transactions AXP, au démarrage, en charge et en veille. Rechercher toute impulsion de validation hors séquence et tout retour vers les rails coupés. Mesurer aussi TS et contrôler la détection des défauts de sonde. Reprendre le routage si les marges sont insuffisantes.

Le firmware doit maintenir la capture inhibée tant que les rails et la séquence de reset ne sont pas validés. Tester la reprise après défaut, journaliser les échecs et transmettre le diagnostic à l’application. L’ouverture de GPIO12 empêche encore de valider la commande sur carte.

## Veille caméra H137

Vérifier J2.17, le rappel R39 et le drain Q2.3 en continuité. Contrôler les niveaux et les injections à la coupure de DOVDD avec GPIO13 bas, haut ou flottant. Mesurer le couplage de MCLK_ESP et les seuils au capteur. Le firmware doit empêcher toute capture en cas de séquence non confirmée.

J2.17, R39.1 et Q2.3 doivent rester continus. Qualifier la commande complète avec GPIO13 raccordé. Relever simultanément PWDN, SDA et MCLK_ESP sur les fronts les plus défavorables avec la nappe définitive. Comparer aux seuils, aux limites transitoires et au courant injecté autorisé par le fournisseur. Refuser toute sortie de veille sans commande. Contrôler aussi les deux orientations du câble USB après reprise de CC1 et CC2.

## Interface SCCB H138

HW vérifie la continuité et la tension des rappels R24 et R25 sur DOVDD, la fuite, la charge de la nappe et les fronts aux deux extrémités. Contrôler aussi les effets de RESETB sur TS et les transitoires sur le pont V33.

L’équipe firmware configure GPIO21 et GPIO14 en drain ouvert sans tirage interne. Démarrer le banc à 100 kHz, mesurer la phase basse, le délai de réponse et l’instant de lecture. En cas d’échec, inhiber la capture, limiter les tentatives et consigner le défaut. La validation à 400 kHz nécessite de nouvelles preuves. La CAO doit conserver le trajet de nappe utilisé pour les essais de capacité.

## Commande GPIO13 H139

HW vérifie la continuité U4.21 à Q2.2 et l’absence de retour de la nappe vers le WROOM. Sur banc, relever simultanément GPIO13, EN_CORE à U153.3, ESP_EN et J2.17 en démarrage, veille, défaut et perte de DOVDD. Comparer les transitoires aux seuils garantis et aux temps de filtrage des entrées. Toute activation du cœur hors séquence, réinitialisation involontaire ou sortie de veille sans commande impose une reprise.

Le firmware doit maintenir la capture inhibée pendant les transitions. Tester les trois états de GPIO13, y compris la haute impédance avant configuration. Conserver les traces et les motifs de réinitialisation. La CAO maintient le trajet de nappe de référence pour ces essais.

## Rappel de GPIO12 H140

HW relie la sortie GPIO12 du WROOM à R110 de 4,7 kΩ sur DOVDD. Le contrôle par parcours du cuivre doit distinguer U4.20 et R110.2 du contact isolé U110.3. Terminer le trajet vers U110, contrôler CLR2_N puis vérifier aux deux extrémités les niveaux limites et la reprise après brown-out. Vérifier la tension à l’entrée U110 quand DOVDD est absent, y compris au démarrage avant configuration de l’ESP32.

Contrôler le découplage aux bornes de U301 pendant les transitions. Observer ADC_A sur U4.15 en balayant le déphasage entre fronts de GPIO12 et acquisition. Le firmware maintient l’autorisation des rails inhibée en cas de mesure incertaine et journalise le défaut. Mesurer la perturbation résiduelle avant de fixer un temps de garde. Répéter avec le chargeur branché et la nappe de série.

La CAO doit vérifier l’accès du gabarit de test à TP14 après sa translation de 0,35 mm. Contrôler les positions de J2 et J3 et les jeux de la nappe par rapport à H139.

## Commande RUN H141

HW vérifie la continuité de la sortie U601.5 vers TP25.1, R40.1, U161.2 et U110.6. Contrôler simultanément TP25, MCLK_ESP et DRV lors du démarrage, de l’arrêt et de la chute de DOVDD. Vérifier la tension admissible et les retours lorsque U161 est hors tension. Avec les deux rails présents, contrôler que DRV reste bas lorsque RUN est bas et suit MCLK_ESP uniquement après autorisation. Vérifier les durées minimales des impulsions aux limites de tension et de température.

Le firmware doit maintenir MCLK_ESP bas pendant les changements d’autorisation, inhiber la capture sur défaut de séquence et journaliser les échecs. La validation en défaut inclut un arrêt sans intervention du firmware. La CAO et le banc doivent garantir l’accès à TP25 et le passage de la nappe. L’essai des commandes reste bloqué par les ouvertures de la logique.

## Effacement asynchrone CLR2_N H142

HW vérifie la continuité U110.4 vers U601.13 et l’isolement actuel de U110.3. Après fermeture de GPIO12 et CLK2, relever la durée des impulsions et les marges entre relâchement de CLR2_N et horloge selon les spécifications du lot U601. Observer TP24 et TP4 lors des transitions de CLR2_N, au branchement USB, en veille et pendant les défauts de rail. Exiger zéro reset parasite et vérifier les niveaux sur PG_MR avec les sorties à collecteur ouvert libérées. Vérifier les fronts SDA et SCK à TP18 et TP19 sur la carte assemblée.

Le firmware consigne les causes de réinitialisation et maintient l’autorisation caméra inhibée en cas de séquence invalide. Les essais de démarrage avant firmware doivent inclure BOOT et IO45. La CAO doit maintenir l’accès du gabarit à TP24 et aux deux points de mesure du bus.

## Historique de la commande ARM38 H143

HW vérifie la continuité du rappel R163 de 4,7 kΩ entre ARM38 et la masse et la liaison de U4.31 à U111.6 et U601.12. La branche de R112.1 est encore ouverte. Refaire le calcul du transitoire après raccordement de R112 et du circuit ARM_RC. Vérifier l’état avant firmware, les fronts de GPIO38, la réponse de U111 et les marges temporelles sur U601.12 vis-à-vis de CLK2. Tester les deux orientations du connecteur, la programmation USB d’une carte vierge et le débogage actif.

Le firmware doit maintenir la caméra inhibée jusqu’à validation de la séquence. Surveiller les autorisations intempestives pendant le démarrage et journaliser les défauts. Mesurer simultanément ARM38, ARM_N et les commandes de démarrage, avec et sans USB. Contrôler les fronts SCCB et l’horloge caméra après reprise de MCLK_ESP et SIO_C. La CAO vérifie les accès au voisinage des deux passifs décalés et le dégagement de la nappe et de J3. Conserver les contraintes de masse et de montage de H142.

## H144 · Variante de bord à qualifier

Les cinq contacts ARM38 doivent être reliés, dont R112.1. CLK2 reste ouvert entre R113 et U601.11. Le plan GND doit conserver une région continue et les 69 vias au contrôle de largeur 0,30 mm. Comparer les retours F.Cu au témoin H143. Toute augmentation sous horloge, USB, vidéo ou commande rapide exclut cette variante. Garder la validation en attente pour ADC_A, AL2 et ARM38. Le passage expérimental en bord In1 ne vaut pas accord pour étendre le routage sur la masse. Comparer à une implantation qui réserve In1 à GND.

HW doit quantifier le bruit couplé et l’erreur ADC en commutation avant qualification. Le firmware maintient les inhibitions caméra si les mesures sont incohérentes et journalise les défauts. Sur banc, observer la montée puis la décharge de C112 avec la charge réelle de CLK2, y compris après un arrêt brutal. Contrôler le seuil, la pente et les temps de maintien sur U601.

## H145 · Accès à la commande de charge

Le PCB doit relier TP21 à la cathode de D9 et à U1.1. Tester sur carte assemblée avant insertion de la caméra et de la batterie. Le point doit rester accessible au gabarit sans toucher le composant voisin. Vérifier la même approche après pose de la nappe et avant fermeture, puis les indications de charge et fin de charge avec ESP32 en veille. Confirmer les limites de courant du circuit VRTC, la chute directe de D9 et les états de CHGLED avant firmware. Le firmware ne peut pas compenser une coupure physique.

H145 ne relie que TP21 et D9.1. La commande de U1.1 et la source VRTC manquent. Ne jamais utiliser un résultat de continuité locale comme preuve de charge, de terminaison ou de réveil correct. La CAO doit vérifier le dégagement de la pointe et du corps du gabarit avec les pièces réelles et leurs tolérances.

## H146 · Commande du buck-boost

HW doit garantir la continuité de PWROK, V33_EN et EN_SENSE et surveiller la commande du TPS63802 avant firmware. Tester sur batterie, USB seul et batterie avec branchements répétés. Surveiller simultanément PWROK à TP28, EN sur U3, EN_SENSE, V33, PG_MR et CHIP_PU. Capturer la phase haute impédance éventuelle de U1 au démarrage et à la coupure. Mesurer le délai réel et la durée du reset aux extrêmes de charge et température. Vérifier la réinitialisation de la logique caméra et l’absence de remise en marche après un défaut ou un appui maintenu. Confirmer le profil usine du PMIC avant de conclure.

Le firmware doit inhiber les sorties caméra pendant toute reprise et consulter la cause de réveil avant une autorisation explicite. Une charge seule peut provoquer la brève exécution de contrôle acceptée par le propriétaire, puis doit rester en veille. L’activation de la caméra en mode charge seule est interdite. La CAO et le banc doivent permettre la prise de mesure sur TP28.

## H147 · Horloge de la première bascule

HW doit relier ARM_N de U111.4 à U601.3. Vérifier les deux portes, la polarité et les entrées asynchrones avant d’autoriser la caméra. Conserver les protections et l’accès aux points de test. Vérifier la répartition des courants dans In2, le rappel de ARM38, les fronts SCCB et la programmation USB après le déplacement des vias. Le firmware doit maintenir les sorties dans leur état sûr au démarrage et pendant un défaut. Tester l’ordre des événements de ARM38, ARM_N, RUN et CLR2_N à la mise sous tension, pendant l’énumération USB et lors de la reprise du watchdog.

Le contrôle sur banc doit inclure les transitions lentes de V33 et la mise en haute impédance des commandes. Vérifier la réponse de CLK1 à un front voisin puis le maintien de la bascule avec CLK2 et GPIO12 raccordés. Aucun front parasite ni validation de la caméra durant la charge seule. L’équipe CAO doit vérifier le dégagement des sondes sur carte assemblée et la tenue du masque près de C8.
