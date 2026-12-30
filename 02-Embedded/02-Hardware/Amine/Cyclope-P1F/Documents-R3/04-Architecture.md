# Architecture matérielle proposée P1F

La colonne de départ est la carte P1E. Les modifications ci-dessous sont des décisions d’étude. Chaque bloc renvoie aux fonctions, aux risques et aux essais correspondants.

## B1 – Entrée USB-C

Fonctions F1 F5 F9. Essais V1 V5 V9.

### État de départ

J1 reçoit le 5 V et les données. D1 à D5 dérivent les décharges près du connecteur. U2 sépare USB5 et VBUS. La TVS en amont reste exposée aux surtensions durables.

### Évolution proposée

Conserver la protection locale et limiter la consommation avant logiciel. La rampe et le disjoncteur nominal de 1,307 A ne donnent aucune autorisation de courant USB. Vérifier la détection de source, le court-circuit à chaud et le retour après défaut.

## B2 – Charge et distribution

Fonctions F1 F5 F7. Essais V1 V5 V7.

### État de départ

U1 AXP2101 gère le pack et VSYS. J3.1 positif, J3.2 sonde, J3.3 masse à vérifier sur contrepartie. U2 protège le seul trajet USB.

### Évolution proposée

Exiger un pack protégé avec sonde et faisceau prémonté. Qualifier courant, température, polarité et mode de charge. Contrôler 0x18, 0x62, 0x63 et 0x64. Tester la terminaison puis la reprise sans démarrage. Confirmer VMID et SW avant tout pontage.

## B3 – Autorisation et extinction

Fonctions F2 F7 F8. Essais V2 V7 V8.

### État de départ

SW1 rejoint PWRON. ALDO4 fournit VLOGIC à EN de U3 et au rappel IRQ. PWROK U1.29 est libre. L’ESP ne peut établir sa propre alimentation.

### Évolution proposée

Créer une mémoire matérielle à courant faible, au repos à zéro, alimentée avant U3. Seul un appui validé peut armer. Détection indépendante du relâchement, arrêt forcé, perte de source et défaut prioritaire effacent l’autorisation. Combiner avec la validité PWROK. Un réveil de U1 ne doit jamais armer la mémoire. L’inhibition doit aussi forcer les rails caméra hors tension.

## B4 – Conversion et reset

Fonctions F2 F7. Essais V2 V7.

### État de départ

VSYS alimente U3. PG aboutit sur une entrée de U4, tandis que R14 et C12 commandent ESP_EN séparément.

### Évolution proposée

Conserver TPS63802 pour abaisser ou élever selon VSYS. Ajouter un superviseur de reset compatible drain ouvert et empêcher le redémarrage en batterie faible. Vérifier plage du 3,3 V, saturation et stabilité. Garder FB éloigné de LX1 et LX2.

## B5 – Alimentation et interface caméra

Fonctions F3 F6 F7. Essais V3 V6 V7.

### État de départ

U1.18, U1.19 et U1.16 rejoignent directement J2.11, J2.4 et J2.10. Le capteur reste à débrancher.

### Évolution proposée

Retirer la liaison ALDO3 vers V15. Générer 1,5 V depuis le 3,3 V par TLV75515P commandé, pour rendre le cœur indépendant de la consigne ALDO3. Interrupteurs bloqués au repos sur ALDO1 et ALDO2. Vérifier tensions réelles avant ouverture et en service. Étudier des LDO fixes si la protection des deux autres rails échoue. Ne jamais réunir des sorties.

## B6 – Calcul, radio et données

Fonctions F3 F4 F9. Essais V3 V4 V9.

### État de départ

U4 reçoit D0 à D7, PCLK, VSYNC et HREF. Il fournit MCLK et les commandes et pilote U1 par I²C. D+ et D− desservent l’USB natif.

### Évolution proposée

Définir une adaptation par direction, y compris le bus SCCB bidirectionnel. Tester démarrage sans firmware, horloge et intégrité des fronts, retour de masse USB et DVP, portée sur monture. Rendre les défauts de flux détectables à distance.

## B7 – Commandes et signalisation

Fonctions F8. Essais V8.

### État de départ

SW2 et SW3 rejoignent U4. SW1 dépend de U1. IRQ est sur TP20 avec R6. D9 fournit un témoin visuel.

### Évolution proposée

Choisir scrutation des événements mémorisés ou liaison IRQ dédiée compatible en tension. Réserver les GPIO après contrôle des broches de démarrage. Différencier les poussoirs par relief. Proposer confirmation sonore sur le récepteur, à valider hors connexion. Prévoir un guide de lumière au-dessus ou sous l’optique, avec cloison opaque.

## B8 – Intégration et thermique

Fonctions F5 F6. Essais V5 V6.

### État de départ

Pince, boîtier, optique et pack restent à qualifier sur maquette.

### Évolution proposée

Fixer le PCB par appuis et retenues hors antenne. Maintenir la caméra par berceau et clip avec reprise de nappe. Éviter la colle sur optique et cellule. Isoler la cellule des vis. Ajouter une surveillance locale indépendante au port et au contact peau, capable de couper même sans firmware.

## B9 – Essai et assemblage

Fonctions F9. Essais V9.

### État de départ

TP1 à TP21 donnent accès aux réseaux existants.

### Évolution proposée

Ajouter des accès EN, DCDC1, PWROK, autorisation et TS, plus une masse de sonde proche. Prévoir détrompage et marquage du contact 1. Conserver quatre couches maximum, masse continue, passifs 0402 à 1206. Valider assemblage et vias selon le procédé JLCPCB retenu.

## Contrat de démarrage et d’arrêt

Le chemin de puissance reste J1, U2, U1, VSYS, U3 puis U4, avec le pack sur U1. Le chemin de commande est distinct. EN exige à la fois autorisation et alimentation valide. Un état indéterminé doit bloquer EN. En arrêt, viser EN ≤ 0,4 V, en marche EN ≥ 1,2 V. Le rappel proposé de 10 kΩ vers DCDC1 et les 100 kΩ vers la masse exigent un PWROK compatible. Ne pas tirer EN par le 3,3 V qu’il produit. DCDC1 nécessite sa propre inductance, son retour FB et ses condensateurs. Si DCDC1 n’est pas garanti, reconsidérer la source de commande.

Le rappel de 1 kΩ simulé sur DCDC1 accélère sa décharge mais consomme environ 3,3 mA à 3,3 V. Étudier une décharge active et un blocage direct de EN par la mémoire d’arrêt. Confirmer par lot l’état des DCDC2 à 5. Une voie activée nécessite la boucle et les composants de puissance appropriés. Une voie inutilisée ne peut rester ouverte que suivant les règles de la variante désactivée.

Un appui bref ne modifie pas la mémoire en marche. La commande d’arrêt normal laisse au logiciel le temps de terminer la trame et d’isoler les interfaces, avec une limite matérielle à définir. Un appui forcé ou un défaut critique coupe sans attendre. Prévenir toute réalimentation par USB, UART, SCCB et GPIO.

Avant acquisition, tenir PWDN haut, respecter RESETB et éviter tout signal injecté sur domaine éteint. Avec DVDD externe, stabiliser DOVDD puis AVDD puis DVDD. Attendre au moins 5 ms après DVDD avant de libérer PWDN, fournir XVCLK au moins 2 ms avant accès et attendre 20 ms après libération de PWDN ou du reset selon la séquence OV3660 §2.4.2. Confirmer l’usage du cœur externe sur le module livré. Isoler les signaux avant extinction.

## Composants supplémentaires à sélectionner

Le verrou, l’anti-rebond et la temporisation d’arrêt doivent fonctionner sur le domaine permanent, à la tension minimale du pack et sans réveil par retour USB. Vérifier consommation, remise à zéro, perte lente et rebonds. Le superviseur de reset doit maintenir U4 en reset pour toute tension invalide. Les deux interrupteurs caméra exigent blocage hors tension, chute compatible sous charge et décharge maîtrisée. Le LDO fixe nécessite une entrée découplée, une commande rappelée au repos et une capacité effective stable. Les traducteurs de niveaux doivent être compatibles avec le sens des lignes, leur fréquence, les fronts et la haute impédance hors alimentation. Le choix du circuit thermique doit permettre une coupure indépendante de U4. Les références et le stock de ces ajouts restent ouverts.

## Révision R2 des blocs proposés

- B1. Distinguer les causes de coupure de U2. Le suffixe L impose un réarmement pour les défauts verrouillés. Qualifier la reprise OVLO séparément. Prévoir une indication accessible de charge indisponible indépendante de U4, sans provoquer son réveil. Définir la plage USB de service puis choisir une hystérésis compatible.
- B2 et B3. Donner priorité au système et délester la caméra si le courant autorisé et le pack sont insuffisants. Conserver un chemin de charge indépendant. Séparer la mémoire d’appui du réveil de U1. Prévoir une mise à zéro matérielle à la perte de source. Exiger une preuve positive de disponibilité avant de libérer EN. Un drain ouvert relâché et un fil coupé sont indiscernables au niveau du rappel. Qualifier une mesure indépendante des rails critiques et le délai maximal de mise sous tension. La commande doit rester bloquée en l’absence de cette preuve.
- B4. Placer une inhibition prioritaire sur EN et mémoriser les pertes de validité en service. Étudier une branche de décharge de 100 Ω commandée uniquement après arrêt de la conversion, avec interdiction de conduction simultanée. À 3,6 V, prévoir 36 mA et 130 mW initiaux, 0,39 mJ à 60 µF. Contrôler énergie impulsionnelle et panne en conduction permanente. Ne pas remplacer le seuil de protection du pack par le seuil du convertisseur.
- B5. Garder le régulateur fixe du cœur en étude. Écarter la seule coupure après détection pour limiter la crête analogique et logique. Préférer des sources à tension bornée dès l’origine, une isolation hors tension des deux côtés et une décharge contrôlée. Vérifier également l’ordre réel des rails au défaut, avec l’horloge et le bus de commande. Choix du module préalable au choix des deux tensions.
- B9. Exposer demande, inhibition mémorisée, validité, EN et rails sur points accessibles. Capturer simultanément les fronts de courant, tensions et reset, y compris sans logiciel.

## R3 – B3 et B7

Alimenter la logique de décision avant le convertisseur. Initialiser les deux mémoires à zéro. Exiger un contact ouvert confirmé après stabilisation, puis un appui qualifié. Donner priorité à la remise à zéro sur défaut ou arrêt. Couper EN indépendamment du logiciel. Un fil PWROK ouvert ne doit pas suffire à prouver la validité. Le superviseur, la temporisation et la consommation de veille restent à dimensionner.
