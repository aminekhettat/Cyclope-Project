# Allocation des exigences R3

Chaque fonction a un pilote de coordination proposé. Chaque métier répond de sa propre obligation. Les critères sont vérifiés en intégration. Les protocoles détaillés restent ceux du chapitre 02. Toute modification doit réviser les trois obligations, le risque et le protocole associés.

## F1 – Recharge hors port

Pilotage proposé par le métier Électronique. Vérification V1. Risques M6 T2 N1 N2 N8 N10.

- F1-D – Conception 3D. Dégager la prise et maintenir le faisceau détrompé sans traction.

- F1-H – Électronique. Protéger l’entrée et assurer la charge autonome sous contrôle thermique, même ESP éteint.

- F1-F – Firmware ESP32. En marche, borner la consommation au courant autorisé et signaler les défauts.

Acceptation commune. Charger et terminer sans réveiller le produit. Tester la reprise après défaut.

## F2 – Démarrage et conversion

Pilotage proposé par le métier Électronique. Vérification V2. Risques M9 T5 T8 T10 N3.

- F2-D – Conception 3D. Garantir le retour mécanique du poussoir et son jeu à la fermeture.

- F2-H – Électronique. Valider la source et le geste, commander EN et maintenir le reset tant que la tension est invalide.

- F2-F – Firmware ESP32. Lire le PMIC avant écriture et échelonner les charges selon la réserve disponible.

Acceptation commune. Une seule montée volontaire, 3,0 à 3,6 V au module en régime.

## F3 – Saisie de la scène

Pilotage proposé par le métier Électronique. Vérification V3. Risques M4 M8 T3 T9 N4 N5.

- F3-D – Conception 3D. Détromper la nappe et maintenir la lentille sans contrainte ni fuite de lumière.

- F3-H – Électronique. Borner les trois tensions dès le premier front et isoler chaque signal hors alimentation.

- F3-F – Firmware ESP32. Séquencer les commandes selon le module, autoriser horloge et acquisition après validation.

Acceptation commune. Cœur entre 1,425 et 1,575 V en régime. Confirmer le brochage et les limites des deux autres voies.

## F4 – Transmission et fraîcheur

Pilotage proposé par le métier Firmware ESP32. Vérification V4. Risques M3 N6.

- F4-D – Conception 3D. Éloigner les masses métalliques de l’antenne et tester la coque portée sur mannequin.

- F4-H – Électronique. Respecter la zone libre de l’antenne et soutenir les pointes radio.

- F4-F – Firmware ESP32. Numéroter et dater les images. Coordonner avec le récepteur le rejet des doublons et l’alerte de perte.

Acceptation commune. Aucune image périmée annoncée comme récente. Délai à fixer avec le récepteur.

## F5 – Protection thermique

Pilotage proposé par le métier Électronique. Vérification V5. Risques M1 M2 M6 T2.

- F5-D – Conception 3D. Isoler la peau des points chauds et spécifier les matériaux et durées de contact.

- F5-H – Électronique. Couper indépendamment du logiciel sur défaut critique ou sonde invalide.

- F5-F – Firmware ESP32. Réduire la charge, prévenir puis arrêter avant la coupure de sécurité.

Acceptation commune. Mesurer cellule, port et coque avec firmware figé. Fixer les limites selon pack et matériau.

## F6 – Tenue et visée

Pilotage proposé par le métier Conception 3D. Vérification V6. Risques M2 M4 M5.

- F6-D – Conception 3D. Coter les fixations, le logement batterie, le passage de nappe et le maintien sous vibrations.

- F6-H – Électronique. Fournir le modèle encombrant du PCB, ses appuis et les zones interdites.

- F6-F – Firmware ESP32. Fournir un mode mire pour mesurer la dérive de visée après remontage.

Acceptation commune. Pas de traction ni pincement. Fixer les tolérances de visée et de masse.

## F7 – Arrêt et interdiction de réveil

Pilotage proposé par le métier Électronique. Vérification V7. Risques T6 M7 N1 N2 N5 N7.

- F7-D – Conception 3D. Éviter le maintien involontaire par la coque et le câble.

- F7-H – Électronique. Mémoriser l’arrêt, inhiber EN et les rails caméra même sur réveil du chargeur, imposer un relâchement réel.

- F7-F – Firmware ESP32. Arrêter le flux, invalider la dernière image et demander la coupure. Prévoir le cas bloqué côté matériel.

Acceptation commune. Aucun réveil sur câble ou bouton déjà enfoncé. Vérifier ensuite une nouvelle marche volontaire.

## F8 – Commande accessible

Pilotage proposé par le métier Conception 3D. Vérification V8. Risques M7 N7.

- F8-D – Conception 3D. Différencier au toucher les trois boutons et assurer une course perceptible sans frottement.

- F8-H – Électronique. Filtrer les contacts et assurer la priorité de l’arrêt forcé sans processeur.

- F8-F – Firmware ESP32. Distinguer menu et arrêt, confirmer sans vision et éviter la répétition du geste.

Acceptation commune. Une action par geste. Valider durées et efforts sur maquette avec utilisateurs.

## F9 – Maintenance et fabrication

Pilotage proposé par le métier Électronique. Vérification V9. Risques N1 N8 N9 N10.

- F9-D – Conception 3D. Prévoir les accès de test, l’insertion USB et les repères de montage.

- F9-H – Électronique. Router les données USB vers le module, prévoir BOOT, reset et sondes. Vérifier ERC et DRC.

- F9-F – Firmware ESP32. Permettre mise à jour et récupération uniquement après autorisation de marche.

Acceptation commune. Programmer dans les deux orientations du câble. Un PC seul ne doit pas démarrer le produit.
