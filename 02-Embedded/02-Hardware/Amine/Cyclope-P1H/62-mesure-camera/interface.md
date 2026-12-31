# Interface proposée pour essai, sans modification du firmware

Sur les pages 07 à 09 de CYCLOPE_GEN3_HW, conserver les commandes autonomes au repos et les points de mesure V33, EN, tensions locales, RESETB et PWDN. Mesurer aussi au bout de la nappe avec un outillage de laboratoire. L’entrée RS_1/2 du TPS389006 mesure une référence commune. Elle ne compense pas la chute du conducteur positif et ne crée pas de fil supplémentaire sur la nappe 24 contacts.

Sur CYCLOPE_GEN3_ESP32CAMSW, mettre les trois commandes à zéro avant toute transaction. Conserver l’inhibition matérielle si le logiciel ne démarre pas. Après remise sous tension du superviseur, vérifier la fin du BIST et le statut des défauts. La version ADJ démarre avec six voies en échelle 1 et des seuils pour d’autres tensions. Une utilisation directe des réglages usine est exclue.

- Vérifier l’adresse physique de chaque exemplaire, l’absence de conflit sur le bus de gestion à 3,3 V et les niveaux des rappels. Ne pas connecter le moniteur au SCCB commuté.
- Configurer et relire VRANGE_MULT, les seuils HF et LF, les filtres et les masques par canal avant toute commande. En échelle 4, les voies rapides avancent par 20 mV. L’ADC lent a une précision distincte. Ne pas recopier les mêmes seuils sans vérifier son erreur.
- Définir les niveaux ACT et SLEEP, les canaux inutilisés et la séquence de masquage au démarrage et à l’arrêt. Tester le chemin NIRQ par injection avant le premier ordre GPIO38. Une interruption latente ou une configuration incohérente interdit la capture.
- Conserver les délais H60 et confirmer les tensions au point de charge. La variante RC H62 ne vérifie pas PWDN et ne garantit pas la purge après un arrêt court. Aucun délai supplémentaire ne dispense du contrôle de RESETB.
- Sur défaut, interdire les nouveaux fronts, couper dans l’ordre et consigner INT_SRC, les causes détaillées et les mesures disponibles avant acquittement. Vérifier que le retour de NIRQ au repos ne suffit jamais à relancer la caméra. Pendant la charge seule, aucune écriture du moniteur ne doit permettre une capture.

Cette affectation reste un protocole de banc. Les codes numériques du calcul de seuils ne sont pas un fichier de configuration validé. Les autres voies possibles pour les mesures amont ne sont pas créditées comme économie de composants.
