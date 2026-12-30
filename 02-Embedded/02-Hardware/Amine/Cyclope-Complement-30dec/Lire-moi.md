# Cyclope GEN3 — décision matériel du 30 décembre 2026

Commencer par la distribution directe et une sonde de pack qualifiée sur banc limité sans cellule. Conserver une variante USB pour comparer l’intégration mécanique. Reporter les essais portés et le choix final du câble. Aucune mesure physique ni qualification de sécurité dans ce dossier.

Lire ensuite fmea-cyclope-2026-12-30.md pour les actions classées. Architecture.md conserve la revue initiale et ses dix essais de validation. Les fichiers v05 et donnees sont des copies de référence. Modeles.md précise les limites des modèles hérités. BOM.csv est une liste de départ, ses stocks sont historiques. Les fichiers F en racine donnent les nouvelles mesures en unités SI, avec le point décimal. Les fichiers de simulation et journaux correspondants sont dans rapide. Les six journaux provenant de essais correspondent aux mêmes fichiers copiés à l’identique.

## F1 — autoriser la charge côté pack, même si le logiciel est bloqué

T2. Le courant de mesure de la CTN et les seuils doivent être cohérents. Le comparateur idéal F1Sonde accepte de 0,24619 à 1,32451 V autour des seuils théoriques à 50 µA. Sur la courbe TH11 de Sonde.cir, −5 °C à 40 µA produit 1,302 V et 50 °C à 60 µA produit 0,25026 V. Ces deux cas seraient acceptés malgré une fenêtre visée de 0 à 45 °C. Les trois courants sont des hypothèses de configuration. L’ouverture approchée par 1 MΩ et le court-circuit par 1 Ω sont refusés. Les tensions extrêmes de source idéale ignorent la saturation du circuit.

Vérifier la référence de cellule et la programmation effective du courant, des seuils et du mode autonome au démarrage. Exploiter la fonction intégrée uniquement si les essais sur émulateur démontrent le refus aux limites avec toutes les tolérances, CTN débranchée ou en court-circuit. Sinon ajouter un contrôle indépendant. Conserver la protection du pack et vérifier séparément le courant USB et la dissipation en charge.

## F2 — interrompre un défaut local pendant le port

T1. F2Defaut place 0,23 Ω devant la fuite sous 4,2 V. À 10 Ω, environ 411 mA et 1,69 W au défaut échappent au seuil de 1,61 A. Sur 30 s, la coupure mémorisée agit pour 5, 10 et 50 Ω. À 100 Ω la hausse simulée atteint 9,67 K et la ligne reste active. L’intégrateur représente une temporisation de 0,5 ms au-dessus de 10 K. Le modèle à un nœud de 60 K/W et 0,2 J/K sert à tester la logique. Ces chiffres ne déterminent aucune limite de contact.

Détecter l’humidité avant mise en tension, surveiller les deux extrémités, couper aussi si une sonde manque. Mesurer les gradients et le retard après coupure sur boîtier fermé. Une seule protection de surintensité ne couvre pas ce besoin.

## F3 — limiter l’insertion avant activation de la caméra

T4. F3Insertion fait varier une rampe idéale de 4,2 V, sans charge aval active. À 30 µF, 0,5 ms donne 252 mA et 0,7 ms donne 180 mA. Pour 200 mA, exiger au moins 0,63 ms effectives à 30 µF. Choisir la valeur nominale en tenant compte des dispersions. Mutualiser rampe, blocage inverse et protection de surtension si la même référence satisfait les trois essais. Vérifier séparément rebonds, inductance, retrait et maintien de VIN sous 5,5 V. Le banc de rampe ne simule pas la surtension.

## F4 — maintenir la régulation pendant les salves

T5 et T8. F4Reserve reprend 50 ms de sollicitation, 85 % de rendement, 3,40 V en sortie, pack vieilli et 140,52 mΩ de boucle incluant 30 mΩ de protection locale. Pour SYS ≥ 2,80 V et ligne ≤ 1,45 A, dix cas sur seize restent dans l’enveloppe. Aucune des quatre charges testées ne convient à 3,0 V à vide. À 3,2 V, 600 mA donnent 2,883 V et 750 mA seulement 2,782 V. À 3,4 et 3,7 V, les quatre paliers passent ce premier tri. Il ne couvre pas les transitoires rapides. Prévoir un mode réduit mesuré, décaler les appels, refuser une salve si la marge manque, arrêter proprement si nécessaire. Relire le seuil VOFF réel avant programmation. Ces courants sont des demandes simulées, pas des limites de cellule.

T10. F4Marges combine neuf cas de tension et de dispersion, pont à 0,1 %, boucle augmentée de 30 mΩ. Sortie calculée de 3,106 à 3,482 V sous sollicitation, avec pointes de ligne jusqu’à 1,727 A. Une tension de sortie apparemment acceptable peut donc masquer un dépassement du budget. Vérifier le délestage, la saturation de la bobine et le démarrage à froid au banc.

## F5 — protéger les domaines de commande

T7. F5Retour reprend le montage BSS138 pour tester ses limites. Avec 2,2 kΩ, la montée maximale atteint 0,556 µs à 200 pF, 0,930 µs à 400 pF et 1,305 µs à 600 pF. Viser 200 pF pour une limite de 1 µs. Le décalage de masse atteint 167 mV dans le pire cas couplé. Vérifier les niveaux relatifs aux deux masses et les injections aux broches. Le solveur a convergé par pas de conductance après échec de Newton direct.

T6. F5Veille additionne quatre injections sur 33 µF. Avec 1 µA par ligne, 100 kΩ laissent 0,401 V après 25 s. Une décharge de 4,7 kΩ donne 24 mV après 1 s. À 5 µA par ligne elle laisse déjà 99 mV après 1 s. Prévoir une marge sur la résistance, les fuites et la capacité, isoler aussi IRQ et PG et commander la décharge seulement à l’arrêt pour économiser 0,70 mA sous 3,3 V. Contrôler le courant hors tension dans les deux sens.

## F6 — protéger les entrées et autoriser la première image

T3. F6Niveaux suppose une diode générique, une sortie de 100 Ω et un rail maintenu par une source idéale. Une commande de 3,3 V injecte 8,9 mA dans le rail à 1,8 V et 26,3 mA s’il est à zéro. Ce sont des illustrations du trajet, sans valeur de limite constructeur. Confirmer la variante du capteur et isoler les sorties avant extinction. Ne supprimer un traducteur que si niveaux, délais et injections sont conformes dans les deux états.

T9. F6Sequence teste trois répartitions de charge. Les seuils de 1,425 et 2,66 V sont simultanément franchis vers 6,026 ms et maintenus entre 6,51 et 7,4 ms. Le courant de ligne atteint pourtant 1,635 A. La sortie de reset doit dépendre des rails valides et des temporisations fournisseur. Vérifier la première trame après chaque reprise. Le signal de validité est observé sans agir sur les commandes.

## Variante F7 — transporter énergie et télémétrie

Même charge caméra 3,3 V et 910 mA, pack à vide 3,2 V, résistance interne et gestion de 340 mΩ, auxiliaires de 120 mW. F7Direct ajoute 75 mΩ en amont et les deux bancs incluent 140,52 mΩ de trajet. Chaque conversion a un rendement hypothétique de 90 %. Le 5 V est idéal et les pertes additionnelles de commutation du port USB sont omises. Le pont consomme par hypothèse 5 ou 25 mA sous 5 V. Ces valeurs ne caractérisent aucune référence.

En direct, le câble véhicule 1,380 A et le pack fournit 1,424 A. Sous 5 V, le câble véhicule 0,680 A et le pack fournit 1,451 à 1,502 A. Les pertes dans les 140,52 mΩ passent de 267 à 65 mW. SYS tombe à 2,716 V en direct et entre 2,689 et 2,707 V en USB. Les deux solutions manquent la cible de 2,80 V. À 453 mA de charge, les deux la respectent. Le régime est statique, sans démarrage, signal USB ni négociation.

Pour utiliser un pont USB périphérique côté source et un hôte côté caméra alimentée, prévoir une gestion explicite des rôles USB-C, par exemple échange de rôles de données par USB PD. Le contrôleur hôte seul ne résout pas la séquence de connexion. Une simple paire de résistances Rd sur la batterie concerne son entrée de recharge. Tester séparément l’interconnexion, y compris avec un chargeur à la place de la caméra.

### Arbitrage économique

Comparer à volume égal le coût complet posé et testé. Le surcoût USB admissible par unité est l’économie sur le cordon, ses connecteurs, l’adaptation I²C supprimée et les retours SAV, moins le surcoût de développement et de qualification divisé par la série. Comparer ce plafond au prix posé du pont, du convertisseur 5 V avec bobine et condensateurs, du contrôle des rôles aux deux bouts, de la protection différentielle et de toute adaptation locale restante. Éviter de compter deux fois une fonction intégrée. À 1 000 pièces, chaque tranche de 1 000 euros d’étude vaut 1 euro par appareil. Sans volume et devis comparables, le minimum économique reste ouvert. Priorité aux essais de décalage logiciel, au réglage de la sonde et à la validation du besoin réel de translation avant ajout de composants.

## Reproduction et réserves

Dans une copie du dossier, exécuter bash reproduire.sh sur la tour. Ce script relance les 11 fichiers .cir de rapide avec LTspice sous Wine, extrait les mesures et contrôle 108 cas, dont des recoupements analytiques pour la sonde, la rampe, la décharge et le pack. Les 24 bancs v05 archivés ne sont pas inclus dans ce compte. Les dix cotations AMDEC initiales ont été recalculées à hypothèses inchangées.

La variante détaillée de F4Marges avec les modèles de commutateur et régulateur a été interrompue au deuxième point en raison du temps de calcul. Sa variante F6Sequence détaillée n’a pas été exécutée. Les sources correspondantes sont dans essais. Dans rapide, F4Marges et F6Sequence remplacent le commutateur par 75 mΩ sans limitation et le régulateur de cœur par une source asservie simplifiée. La rampe d’entrée vaut 500 µs, le pas maximal 1 µs. Ignorer la colonne defaut qui recopie SYS. Les crêtes rapides peuvent être sous-estimées. Ces deux bancs ne prouvent ni le temps de démarrage réel ni le comportement en limitation. Les protections sont étudiées séparément, sans validation intégrée. Les profils de consommation, la thermique, les seuils, la compatibilité USB et les délais du module restent à mesurer.
