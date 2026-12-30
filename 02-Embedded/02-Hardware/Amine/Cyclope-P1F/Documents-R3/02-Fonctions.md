# Analyse fonctionnelle P1F et essais de réception

Les fonctions F1 à F7 reprennent les identifiants du monobloc P1. F8 et F9 rendent explicites la commande et la maintenance. Chaque essai V est à réaliser sur matériel. Les observations numériques de la note de preuves ne clôturent aucun essai physique.

## F1 – Recharge hors port

À J1, accepter 5 V dans les limites de la source. À J3, charger uniquement un pack valide et arrêter au terme prévu.

Blocs B1 B2. Risques M6 T2 N1 N2 N8 N10.

### V1 – Contrôle

Brancher dans les deux sens, port PC faible puis chargeur. Mesurer courant et tensions TP10 à TP13. Injecter surtension, court-circuit, CTN ouverte et court-circuitée. Vérifier inhibition autonome, fin puis reprise sur émulateur de cellule. Complément R2 — Inhiber avec sonde invalide ou pack absent. Provoquer une reprise de charge après terminaison, sans autorisation de marche. Distinguer récupération après surtension et réarmement du disjoncteur. Vérifier la reprise de charge sans réveil.

## F2 – Démarrage et conversion

Au premier appui long, autoriser une seule montée du 3,3 V. Maintenir le reset tant que la tension est invalide.

Blocs B3 B4. Risques M9 T5 T8 T10 N3.

### V2 – Contrôle

Sur batterie, USB et les deux, observer DCDC1, PWROK, EN, PG, TP4 et TP5. Imposer batterie faible, PG bloqué et délestage. Après stabilisation, exiger 3,0 à 3,6 V au module et aucune boucle de redémarrage. Complément R2 — Inhiber la caméra si la puissance manque sans batterie apte au relais. Injecter DCDC1 faible au départ puis en marche, PWROK ouvert ou bas, et pointe combinée de 858 mA. Contrôler le défaut mémorisé et la tenue du reset. Au raccordement du pack avec bouton déjà maintenu, exiger zéro démarrage avant relâchement puis nouvel appui.

## F3 – Saisie de la scène

Sur J2, établir E/S, analogique puis cœur. Garder les lignes isolées avant validation et garantir une première image exploitable.

Blocs B5 B6. Risques M4 M8 T3 T9 N4 N5.

### V3 – Contrôle

Mesurer TP14, TP15, TP16 sur charge fictive. Exiger cœur entre 1,425 et 1,575 V en régime, aucun dépassement au démarrage. Injecter défaut avant et pendant acquisition, puis contrôler mire, champ, netteté et bruit à chaud. Complément R2 — Mesurer les crêtes dès le premier front sur les trois rails et le retour par chaque signal quand la caméra est éteinte. Valider les limites du module exact.

## F4 – Transmission et fraîcheur

Pendant la marche, associer horodatage et numéro de séquence à chaque trame. Signaler toute interruption au récepteur.

Blocs B6. Risques M3 N6.

### V4 – Contrôle

Essayer 5 puis 10 images/s sur fantôme en rotation. Perdre, retarder et répéter des trames. Vérifier rejet des doublons et alerte accessible à expiration du délai à définir. Aucun résultat périmé présenté comme actuel.

## F5 – Protection thermique

Surveiller séparément cellule, surface de contact et entrée USB. Une sécurité indépendante doit couper l’énergie dangereuse même si U4 est bloqué.

Blocs B1 B2 B8. Risques M1 M2 M6 T2.

### V5 – Contrôle

Instrumenter port, cellule, caméra et coque à 25 et 35 °C ambiants. Bloquer le logiciel et injecter une panne de sonde. Vérifier coupure avant les limites définies pour le matériau, le temps de contact et le pack.

## F6 – Tenue et visée

Transmettre les efforts par la coque. Préserver la cellule, la nappe et l’axe optique pendant les mouvements.

Blocs B8 B5. Risques M2 M4 M5.

### V6 – Contrôle

Sur gabarit, essayer montage, démontage, vibrations et gonflement simulé. Mesurer dérive de visée et continuité, rechercher pincement, traction et vignettage. Tolérances à fixer au plan.

## F7 – Arrêt et interdiction de réveil

Après extinction, maintenir U4 et CAM1 hors tension jusqu’au prochain appui valide. Un branchement USB ne doit jamais lever cette interdiction.

Blocs B2 B3 B4 B5. Risques T6 M7 N1 N2 N5 N7.

### V7 – Contrôle

Éteindre, retirer puis rebrancher le câble. Répéter jusqu’à fin de charge, traversée de 3,3 V batterie, retrait du pack et rebonds. Capturer EN, TP4, TP5 et TP14 à TP16. Exiger EN ≤ 0,4 V après décharge, aucune impulsion de démarrage, aucune image ni émission. Vérifier ensuite un démarrage volontaire. Complément R2 — Mesurer séparément EN, la décroissance du 3,3 V et le courant résiduel. Maintenir le bouton pendant la coupure puis provoquer un défaut fugitif sans réarmement. Au raccordement du pack avec bouton déjà maintenu, exiger zéro démarrage avant relâchement puis nouvel appui.

## F8 – Commande accessible

Permettre de repérer et actionner trois boutons mécaniques sans vision. Appui bref en marche pour le menu, appui long pour marche ou arrêt. Distinguer acquisition et repos.

Blocs B3 B7. Risques M7 N7.

### V8 – Contrôle

Contrôler TP7 à TP9 et TP21 sous rebonds, appui maintenu, frottement et logiciel figé. Une action par geste. Vérifier identification tactile et confirmation non visuelle avec utilisateurs après qualification physique. Complément R2 — Après un appui maintenu, exiger un relâchement puis un geste neuf. Déterminer les durées sur prototype accessible. Au raccordement du pack avec bouton déjà maintenu, exiger zéro démarrage avant relâchement puis nouvel appui.

## F9 – Maintenance et fabrication

Permettre programmation et diagnostic sur PC après autorisation volontaire. Rendre chaque domaine mesurable avant raccordement du capteur.

Blocs B1 B6 B9. Risques N1 N8 N9 N10.

### V9 – Contrôle

Programmer, déboguer et récupérer via BOOT et reset avec câble réversible. Vérifier que le PC seul ne démarre pas la carte. Vérifier ERC, DRC, parité, nomenclature, sens des connecteurs et accès aux sondes. Distinguer récupération après surtension et réarmement du disjoncteur. Vérifier la reprise de charge sans réveil.
