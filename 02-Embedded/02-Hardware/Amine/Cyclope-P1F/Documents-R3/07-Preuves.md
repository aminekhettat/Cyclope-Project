# Registre des preuves et décisions de qualification

Les chemins sont relatifs à Documents/Codex-Tour. Les simulations sont des aides à la décision. Les seuils de réception portent sur le matériel et doivent être vérifiés au point d’utilisation.

## V1 et V7 – USB, recharge et autorisation

Cyclope-P1F/RetourUSB, fichiers Retour, Partielle et Faible. 36 scénarios sur trois profils de réveil. Parmi les 18 sans verrou, 12 font remonter le rail. Dans les 18 avec verrou, le modèle maintient 0 V car le signal est explicitement inhibé. Le courant de charge est imposé par une loi simplifiée sur condensateur. Ces résultats illustrent la logique souhaitée. Ils ne démontrent ni la réalisation du verrou ni la fin de charge du pack réel. Vérifier la tension de fin, le courant de terminaison et la reprise avec le pack choisi, y compris interruption du câble pendant la charge. L’arrêt de la charge ne signifie pas déconnexion physique du chargeur.

La fiche X-Powers v1.4 archivée sous Cyclope-P1F/C3036461.pdf décrit les sources de réveil en 6.5.4.2, la terminaison et la reprise en 6.7.3. Le tableau des sorties en 6.6 autorise la personnalisation. Distinguer 0x80 et 0x90 pour les activations, 0x92 à 0x95 pour les consignes, 0x23 pour les protections et 0x25 pour PWROK. Relever les registres avant première écriture sur carte équipée. Exiger une confirmation du profil par lot. Ne pas désactiver les protections pour faire disparaître un défaut.

## V2 et V7 – Conversion, reset et arrêt

Cyclope-P1F/Sequence/TI.log et verification.txt. À 762 mA imposés au convertisseur, minimum en transition 3,180 V et maximum au démarrage 3,463 V. Ce cas ne comprend pas les 96 mA supplémentaires du cœur sur le 3,3 V. La fenêtre s’arrête à 2,442 V pendant la décharge. Vérifier le retour complet à l’arrêt. Cycle.csv cas 5 montre la dépendance au maintien de charge de DCDC1. Fixe.csv cas 10 donne 2,108 V en entrée, la tenue à 2 A annoncée dès 2,3 V ne couvre pas ce cas. Ne pas déduire une coupure batterie du seul seuil de régulation.

## V3 – Caméra

Cyclope-P1F/Sequence/Limite.csv et Coeur.csv. Six dépassements sur 18 injections à courant limité sur la voie commutée. Le TLV75515P simulé séparément maintient environ 1,495 à 1,516 V. La montée des deux autres rails et la protection des signaux doivent encore être qualifiées. Le plan du module repris dans Cyclope-P1E/Dossier/CAM1.csv indique 2,8 V au contact 11. Ne pas choisir la variante 1,8 V sans confirmation. Le capteur et son module ne sont pas interchangeables pour cette décision.

## V4, V5, V6 et V8 – Usage

Cyclope-P1/Etude.md et masses.csv sont des hypothèses de conception. Pour les essais à venir, consigner version, montage, température, heure, mesure brute, verdict et responsable. Aucune preuve physique de fraîcheur du flux, d’innocuité thermique, de maintien sur monture ni de commande accessible. Conserver l’AMDEC ouverte.

## V9 – Carte et passage au prototype

Cyclope-P1F/test-reports/avant contient les contrôles KiCad 9.0.8 de P1E. DRC, connexions non routées et parité sont à zéro. Les dix signalements ERC concernent FB1 à FB4, LX1 à LX4, GPIO1 et SW. Justifier chaque broche selon le profil livré. La P1E comporte 171 vias dont un en pastille sous U1.41. Vérifier remplissage et métallisation, retour ESD, impédance USB, étranglements à 0,13 mm sur USB5 et V33. Le catalogue P1E conserve R4, R10, R16, R17 et R18 à 0,1 %. Recalculer les seuils UV, OV et FB avec tolérances cumulées avant substitution à 1 %. Les disponibilités historiques ne valent pas confirmation pour la série.

Ordre de validation proposé. D’abord obtenir le profil du PMIC, le plan du module et la spécification pack. Ensuite qualifier la commande d’arrêt et la conversion sur carte d’évaluation avec limitation de courant, émulateur de cellule et charges fictives. Refaire le schéma et le routage lorsque les interfaces sont établies, puis ERC, DRC, parité, revue mécanique et fabrication. Sur prototype, tester les défauts avant raccordement des organes fragiles. Terminer par le contrôle thermique sur mannequin et la validation d’usage.

## Suite des essais

Les limites des anciens bancs restent valables pour leur version. Le chapitre 08 complète V1, V2, V3, V7, V8 et V9. Il sépare mesures simulées, calculs de marge et vérifications sur banc encore nécessaires.

## R3 – V2, V7 et V8, bouton fermé au raccordement

Dans Verification-R3/Maintien.cir, le bouton reste fermé de 0 à 310 ms, puis ouvert jusqu’à 580 ms. Le filtre 10 kΩ et 10 µF démarre déchargé. Il indique brièvement un faux relâchement. Barm mémorise le relâchement et Bset la marche via des sources comportementales et deux condensateurs numériques de 200 µF. Ces capacités représentent des états de calcul. Elles ne dimensionnent pas la carte. Bkill force EN bas en absence de demande ou pendant l’effacement. La sortie 3,3 V est idéale.

Sans garde, le rail monte avant le geste volontaire dans trois cas sur trois. Avec garde, le signal brut et le signal filtré doivent tous deux indiquer le relâchement. Aucun démarrage parasite dans les trois profils et 3,3 V à 785 ms après nouvel appui. Les profils correspondent au réveil sur demande, au réveil USB et au seuil batterie. Le scénario démarre avec USB présent et batterie modélisée. Il ne couvre ni toutes les rampes ni un contact intermittent. La correction logique ne garantit pas la durée minimale du relâchement. La commande d’arrêt est imposée dans R2, hors fenêtre ici. Tester le véritable arrêt forcé, la coupure brève, le rebond, le câble seul et la perte du logiciel sur prototype instrumenté.
