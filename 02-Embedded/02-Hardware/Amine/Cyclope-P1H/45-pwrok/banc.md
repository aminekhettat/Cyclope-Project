# F7 · Acquisition de deux branchements après arrêt

Partir du produit éteint et déchargé côté 3,3 V. Employer un émulateur de cellule et une source USB limitée, avec sondes haute impédance. Observer séparément le temps de décharge qui suit l’arrêt. Tester les deux arrêts sur la même touche, carte vierge et programmée, puis touche bloquée, IRQ maintenue, remontée de la tension batterie pendant la charge, terminaison et reprise. Conserver en parallèle courant de charge, courant d’entrée, CC et identité du lot.

Le fichier d’entrée de capture.py est un CSV séparé par des points-virgules, avec une ligne d’en-tête dans cet ordre.

```
t;VBUS;SYS;PWROK;EN;V33;CHIP_PU;IO;A;D
```

Temps en secondes, tensions en volts, séparateur décimal point. IO, A et D sont les rails caméra. Employer des voies synchronisées sans interpolation. Exécuter python3 capture.py fichier.csv. Le code de sortie 1 impose examen de la trace ou correction du format. Les seuils de diagnostic choisis sont 400 mV sur EN et 100 mV sur les rails coupés et CHIP_PU. Une excursion EN de 1,07 V signale un démarrage possible. Une montée de V33 n'établit pas à elle seule une exécution du firmware. Observer CHIP_PU, l’activité de démarrage et le courant du module.

Le script attend une séquence basse, haute, basse, haute de VBUS avec 0,8 et 4,75 V comme repères de banc. Un contact incomplet ou une chute de câble doit être examiné séparément. Pas maximal proposé de 10 ns pour la fenêtre brève. Pour les essais longs, utiliser en complément des déclenchements matériels sur les sorties interdites, une surveillance continue et des acquisitions rapides autour des événements. Documenter bande passante, temps mort, bruit, décalage et incertitude des sondes. Le code 0 ne garantit rien entre échantillons, en dehors de la fenêtre ni pour les événements plus courts que la réponse de mesure. Le script ne qualifie ni la tension négative, ni le protocole USB, ni le profil de charge. Les tests de tests.py sont synthétiques.
