# Vérification locale de la correction

L’inventaire contient les contrôles KiCad de H227, H244 et H285. Aucun pipeline GitLab à la racine du dépôt. Aucun déclenchement externe autorisé.

Propriétés à tester sur chaque copie et sur rapports fictifs mutés, avant toute qualification : référence de carte et empilage identiques, profils complets, même carte et même schéma à chaque contrôle, ERC sans défaut, aucune rupture, aucune divergence et aucune violation restante, y compris les avertissements. Le contrôle doit refuser un rapport absent, vide, périmé, incomplet ou dupliqué, détecter un défaut injecté puis accepter une série saine. Aucun jeu de résultats incomplet ne donne accès à la fabrication.
