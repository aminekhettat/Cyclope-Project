# H33 · Détection précoce de perte de PG

**Rejet du temporisateur MOS seul.** Objectif système F7, couper même pendant le masquage de KILL et ne jamais réarmer sur retour de PG. Le banc [H32](../32-preavis/README.md) sert de référence. Une coupure de PG trop courte ou trop précoce laisse la caméra dans un état incertain. Aucun crédit de sécurité alloué au logiciel.

[Schéma d’étude](Verrou.pdf) · [Usages](defaut.csv) · [Fenêtre de détection](fenetre.csv) · [AMDEC](AMDEC.csv)

## Principe et coût

Q331 BSS806NH6327 relie CLR2_N de U82 à PG_KILL quand la tension de grille dépasse suffisamment celle de sa source. R332 de 39 kΩ sépare ce nœud de SAFE. R331 charge C331 depuis MEM. La diode intrinsèque va de PG vers CLR2_N. Le retour de PG ne doit pas produire de nouveau front de DEM. Quatre poses supplémentaires déjà référencées dans T3 pour l’option 3, soit 122 pièces projetées au lieu de 118. Gain de sécurité insuffisant pour ce coût. Pas de réservation de volume dans la CAO.

## LTspice 26.2.1

96 cas de fonctionnement avec appuis puis 81 cas à front DEM unique. Les deux bancs utilisent SYS de 4,8 / 3,7 / 3,16 V et respectivement Vto de 0,30 / 0,525 / 0,75 V et C331 de 50 / 90 / 110 nF. Coins corrélés exploratoires. Les profils ont aussi des durées de montée différentes. Les résistances sont nominales. Modèle MOS niveau 1 issu de H30, capacités fixes et logique comportementale. Aucun modèle fabricant validé pour cet assemblage. Les temps de déclenchement ne constituent pas des limites garanties.

|R331|Démarrages maintenus au contrôle à 3,95 s, scène menu|Démarrages maintenus sur front isolé|Temps avant arrêt si PG absent, ms, front isolé|
|---|---|---|---|
|160 kΩ|0/3|0/3|0,52 / 1,96 / 4,20|
|390 kΩ|1/3|1/3|1,26 / 4,78 / 10,26|
|1,6 MΩ|2/3|3/3|5,17 / 19,81 / 42,62|

Dans defaut, option 0 contourne la commande de remise à zéro supplémentaire et conserve les parasites du banc. Elle maintient EN dans les trois essais menu et manque les trois défauts de 10 ms au second appui (scène 7). L’option 3 coupe les deux systèmes effectivement démarrés dans cette scène. Au coin 4,8 V, MEM au repos est imposé à 300 mV, égal au seuil modélisé. Le banc isolé impose 100 mV à ce coin et change aussi la commande de PG. Ces essais ne permettent pas d’attribuer l’écart à une cause unique.

Dans fenetre, évènement 0 sans panne, 1 avec PG absent et 2 à 8 avec impulsion de 1 ms à 2, 5, 10, 20, 40, 80 ou 100 ms après DEM. PG initialement bas pendant 1,5 / 3 / 15 ms. À 3,16 V, option 3, une perte à 20 ms après DEM passe inaperçue alors que PG était déjà monté. La perte à 40 ms déclenche la coupure. La durée intégrée de 245 ms signifie maintien jusqu’à la fin de simulation. Une extinction tardive après un autre appui ne prouve pas une réaction immédiate au défaut.

Pour la suite, distinguer la première validation de PG de sa disparition par mémorisation numérique avec délai maximal de démarrage indépendant. Exiger une inhibition matérielle des sorties caméra dès le défaut, avant perte du 3,3 V. Vérifier séparément le seuil de PG, la durée de maintien des rails et l’absence d’injection décrite en [H16](../16-dvp/README.md).

## Reproduction et contrôle physique

Exécuter python3 generation.py puis les deux .cir avec LTspice -b et python3 controle.py. Dans bilan.txt les trois chiffres par mesure suivent l’ordre des coins. Les quatre groupes sont initial, run, post et memend puis vient le dépassement de SYS en volts. Les neuf dernières lignes donnent les intégrales en ms.

Exécuter dans l’ordre python3 kicad.py, python3 schema.py et python3 placement.py sous KiCad 9.0.8. Feuille partielle du verrou avec temporisations T3 et option 3. La carte temporaire à quatre couches vérifie les empreintes du bloc uniquement. R321 déplacée après court-circuit avec C83 au premier placement. ERC nul et parité conforme, 0 violation géométrique aux deux espacements 0,15 et 0,20 mm. Les 56 non-connectés expliquent le code DRC 5. Aucune piste, qualification JLCPCB complète, intégration 3D ou mesure physique. Ne pas fabriquer.
