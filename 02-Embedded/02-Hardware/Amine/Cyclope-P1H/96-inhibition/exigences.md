# H96 · Inhibition après disparition d’un rail de la caméra

F3, F4, F7, F9 et F18. Détecter la disparition isolée du 2,8 V numérique ou analogique malgré EN haut, sans neutraliser l’arrêt asynchrone par EN de H60. Conserver U601, KILL et la porte XCLK active. Au retour du rail, interdire la reprise sur ordre maintenu. Vérifier les cas de fronts parasites, la marge avant perte de régulation, l’arrêt avec GPIO13 maintenu bas, les retours et le coût. Ne pas assimiler un détecteur de perte totale à un superviseur de précision.
