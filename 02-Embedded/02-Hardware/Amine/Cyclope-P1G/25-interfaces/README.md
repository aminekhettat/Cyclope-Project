# F1, F3 et F7 · Brochage et démarrage à haute impédance

**Retirer des bancs les anciennes fiches 08, 09 et 11.** Les révisions 08b et 09b alignent le connecteur J3 sur la carte de référence. La révision 11b corrige le retour de R6 sur les trois variantes caméra. Le lot 25 ajoute un filtre sur chaque commande pour essais avec séquenceur de laboratoire.

|Interface|Défaut détecté avant intégration|Correction et vérification|
|---|---|---|
|J3 pack|Les schémas d’émulateur plaçaient GND en 2 et TS en 3. La carte principale affecte ces contacts en sens inverse.|1 BAT, 2 TS, 3 GND. CTN entre 2 et 3. Comparer les numéros physiques et la vue du connecteur côté câble à chaque assemblage.|
|Commande EANA|Une marque de non-connexion sur R6.2 supprimait le rappel sans erreur ERC.|R6.2 vers GND dans les trois schémas, contrôle de R6.1 vers U3.3. Les broches physiques NC des TLV755 restent libres.|
|Autorisation du limiteur|Le même nom ARM désignait l’état d’armement du verrou et la commande du limiteur caméra.|Réserver ARM à l’observation du verrou. CAM_REQ est commandée séparément depuis CMD0. Ne jamais les relier.|

[Contrôles des dix netlists](contrats.csv) · [Charge de référence](../09-temperature/Reference.pdf) · [Deux rails](Interne.pdf) · [Trois rails VIO 1,8 V](VIO18.pdf) · [Trois rails VIO 2,8 V](VIO28.pdf)

## Pourquoi l’ERC n’a pas suffi

Les générateurs comparaient les broches exportées aux chaînes de connexion qui produisaient le schéma. Une erreur de spécification pouvait donc être reproduite à l’identique. Le nouveau contrôle lit les netlists exportées par KiCad avec ses propres attentes et réinjecte séparément les deux fautes dans des copies en mémoire. La colonne du nombre de broches décrit le fichier lu. Seules les interfaces codées dans contrats.py sont vérifiées. La cohérence du connecteur n’identifie pas la polarité du pack réel.

Sur un émulateur isolé, sans chargeur ni autre chemin de masse, l’inversion de TS et du négatif place le retour de puissance à travers la CTN. Avec 10 Ω de charge fictive, [36 simulations de retour incluant trois charges](retour25.csv) donnent pour ce sous-ensemble 3,17 à 4,16 V au bon brochage et 1,23 à 12,69 mV après inversion. Un retour par USB ou par les sondes d’un oscilloscope peut masquer le défaut. Vérifier la continuité hors tension. Ne pas essayer l’inversion sur cellule.

## Commandes filtrées

Le [TLV755P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) impose de commander EN au-dessous de 0,3 V et au-dessus de 1 V. La décharge interne de 120 Ω concerne la sortie. Le [TPS2553-1](https://www.ti.com/lit/ds/symlink/tps2553-1.pdf) spécifie 0,66 V et 1,1 V. Pour les deux familles, tester un repos sous 0,3 V et un état actif au-dessus de 1,1 V.

- [72 essais de comparaison](activation25.csv) avec fuite de 1 à 100 MΩ vers une ligne de 3,45 V, couplage de 1 à 20 pF et entrée fictive de 8 pF. Sans rappel, 18 cas sur 18 dépassent la limite au repos. Avec 100 kΩ seuls, les 18 fronts l’excèdent aussi. Le filtre de 10 kΩ et 6 nF effectifs améliore ce résultat mais la décharge dépend de la capacité.
- [216 essais de dimensionnement](robuste25.csv) avec série 1 kΩ, rappel 4,7 kΩ et 10 nF nominaux. Résistance de source totale de 990 à 1 300 Ω, capacité effective de 6 à 11 nF. Les niveaux de commande sont abaissés de 5 % à partir de 1,8 ou 3,3 V. Le pire repos avant commande atteint 16,2 mV par excès, le minimum actif à partir de 40 µs vaut 1,299 V et la tension maximale 220 µs après passage en haute impédance vaut 54,2 mV par excès. Le séquenceur doit disposer de ces marges et surveiller les tensions réelles. La pente lente, les injections négatives et le comportement de la sortie du pilote hors tension restent à caractériser.

Les trois ERC du lot 25 passent. La [liste consolidée](achats.csv) totalise 174 positions et 54 références en configuration cœur interne. Les six passifs supplémentaires utilisent des références existantes. En reprenant les tarifs publics du lot 21, la fourchette partielle devient 15,36 à 26,11 USD. Refaire le placement, la consommation et le séquencement complet avant de choisir la variante. Les bancs du lot 11 imposaient directement la commande et ne prouvent pas ces timings.

## Reproduction

Lancer les générateurs schema.py dans les dossiers 08, 09 et 11 si nécessaire. Depuis ce dossier, lancer python3 filtrer.py, python3 contrats.py et python3 achats.py. Rejouer les trois .cir avec LTspice puis python3 resultats.py. Les tests de non-régression sur fichiers ne remplacent pas la vérification des composants et du faisceau au banc.
