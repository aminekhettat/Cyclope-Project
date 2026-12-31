# Contrat d’essai entre matériel et firmware

Affectation à CYCLOPE_GEN3_HW, feuilles 07 à 09, et CYCLOPE_GEN3_ESP32CAMSW. Aucun changement de firmware déployé. Ce contrat concerne le candidat à deux fronts uniquement.

1. Au reset, en veille, pendant la charge seule et en défaut, maintenir GPIO38 et GPIO11 bas et la commande du cœur basse. Réinitialiser les deux bascules par leurs entrées asynchrones. Le signal de mise à zéro doit aussi couvrir toute perte de rail aval. Cette dernière condition manque dans la variante testée.
2. Précharger GPIO12 bas en drain ouvert, laisser GPIO13 relâché en drain ouvert. Ne pas activer les rappels internes. Vérifier les rails avant les interrupteurs puis aux bornes du module. Appliquer IO puis analogique puis cœur. Démarrer le délai sur la dernière mesure valide du cœur. Une perte de validité annule l’essai.
3. Après au moins 5 ms, demander PWDN bas par GPIO13. Émettre sur GPIO38 une seule impulsion propre. La première bascule ouvre le chemin de commande. Vérifier PWDN bas au capteur, lancer l’horloge 24 MHz depuis GPIO11 et vérifier sa présence. La mesure côté ESP de GPIO13 seul ne prouve pas l’état derrière le transistor.
4. Attendre au moins 1 ms après la sortie de veille effective, avec marge de temporisation. Envoyer la deuxième impulsion. Relâcher GPIO12, vérifier RESETB haut. Attendre au moins 20 ms après ce dernier changement et 2 ms d’horloge valide avant tout accès SCCB.
5. À l’arrêt, finir la capture, arrêter les transactions, imposer RESETB bas, arrêter GPIO11 bas, relâcher GPIO13 et confirmer PWDN haut. Couper ensuite le cœur, l’analogique et enfin IO. Ne jamais utiliser un troisième front pour couper la caméra. En cas de défaut, interdire les captures, journaliser et exiger une nouvelle autorisation après la séquence complète de remise à zéro.

Le compteur de fronts ne mesure aucun délai. Une impulsion parasite en plus du premier ordre ou une libération de reset sans sortie de veille doit être traitée comme un défaut. Il reste à qualifier les durées, les niveaux, la détection aval et la résistance aux parasites hors firmware.
