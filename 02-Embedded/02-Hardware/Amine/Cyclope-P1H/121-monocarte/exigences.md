# H121 · Intégration provisoire sur copie

Décision du propriétaire. Geler pour le premier routage le contour H72 à 51,5 × 19,55 mm avec décrochement à 20,45 mm, quatre couches de cuivre et épaisseur 1 mm. Une seule carte. WROOM N16R8, AXP2101, TPS63802 sur SYS, OV3660 et trois TXU0104. Passifs impériaux 0402 à 1206. Schéma hiérarchique, nomenclature, placement, routage, essais et décompte des écarts. Préserver les témoins.

CYCLOPE_GEN3_HW reçoit les fonctions électriques F1 à F9. CYCLOPE_GEN3_ESP32CAMSW reçoit la séquence, la veille, le diagnostic et la lecture des commandes F3 à F18. La CAO vérifie H119, l’accès à J2 et J3, l’antenne, le pack, le capot et 50 g tout compris. La dimension du PCB est provisoire. Ne pas en déduire une approbation définitive des dimensions de coque. Aucun achat ni ordre de fabrication.

## Critères de passage à la revue suivante

- F1 et F2. USB 5 V sans PD. Établir le courant autorisé, le seuil proche de 6 V, les retours hors tension et la résistance aux décharges IEC sur produit assemblé. Aucun crédit de conformité sur schéma seul.
- F3 et F4. Conserver les trois TXU0104 pour les onze retours. Vérifier les rangs de J2 et les tensions avant de connecter la caméra. Comparer les temps d’établissement et de maintien au récepteur avec la nappe et les deux tronçons routés.
- F5 et F6. Refuser toute combinaison dépassant 50,00 g avec incertitude, pince et accessoires. Vérifier les limites peau et cellule, l'étanchéité et les vibrations sur pièces réelles.
- F7, F8 et F18. B1 long local, B1 court menu et validation, B2/B3 navigation avec événements doubles transmis. Après arrêt, seul un contrôle silencieux suivi de veille profonde est admis lors de la charge. Tester watchdog, appui coincé et perte du téléphone. Journaliser les défauts.
- F9. Exiger zéro connexion ouverte, aucune erreur ERC, DRC ou parité, marquage lisible, validation des règles JLCPCB et de la pose sur les deux faces. Raccordement de la caméra et du pack sans soudure ni retournement. Confirmer l'accès tactile avec les utilisateurs.
