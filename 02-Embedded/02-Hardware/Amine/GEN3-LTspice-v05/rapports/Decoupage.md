# Contrôle du convertisseur à découpage

Le calcul LTspice de 2,4 ms a atteint sa fin. Les extrema de tension ont été relus sur la courbe binaire avec une tolérance de 5 mV. Le modèle TI avertit sur les coefficients d’émission de certaines diodes internes.

Batterie de 3,2 V à vide. Pont de 511 et 91 kΩ, inductance de 470 nH avec 26 mΩ, boucle de 110,52 mΩ et 300 nH, interrupteur déjà passant de 75 mΩ. Capacités utiles de 22, 10 et 33 µF. Les charges agrégées valent 195, 505, 400 puis 910 mA. Ce banc simplifie les LDO et la limitation du port.

- Maximum avant 1,4 ms de 3.4563 V, phase incluant le premier palier.
- Entre 1,4 et 2,4 ms, sortie de 3.2044 à 3.4122 V.
- Minimum de VSYS de 2.9839 V sous charge et minimum de VIN en stress de 2.7206 V.
- Courant cellule moyen de 1.1952 A entre 1,93 et 1,99 ms.
- Courant de bobine absolu maximal de 2.176 A. Une marge de 20 % demanderait 2.612 A, à comparer à 5,5 A annoncés pour la saturation. Contrôler séparément le courant efficace et l’échauffement.

La plage de 3 à 3,6 V en charge est respectée dans ce seul essai. La vérification du démarrage, des domaines de protection et de la cellule sur carte reste indispensable.
