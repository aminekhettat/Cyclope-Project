# 100 · Effacer un défaut sans libérer immédiatement le départ

**Décision** — Réserver cette commande à un banc instrumenté avec émulateur limité en courant et en énergie. Un bouton unique directement relié à RAZ laisserait la protection en mode transparent pendant l’appui. Le risque IN57 interdit de retenir ce câblage pour le porteur.

## Du schéma à la mesure

Le [schéma](Depart.pdf) reprend le [filtre Double](../99-redondance/README.md). La broche 6 de U1 rejoint le contact J7 et un rappel R9 de 10 kΩ vers SYS. R9 réutilise la [référence JLCPCB C25744](https://jlcpcb.com/partdetail/C25744). J4 permet déjà de retenir ALERTE à la masse. L’[INA300, §7.3.8 et figure 7-8](https://www.ti.com/lit/ds/symlink/ina300.pdf) demande au moins 20 µs à zéro sur LATCH pour effacer une alerte après disparition du dépassement. Une ligne coupée en aval ne consomme plus de courant mesurable même si le défaut physique subsiste.

|Instant du modèle|Action du banc|Critère proposé pour l’essai sur table|
|---|---|---|
|24 à 53 ms|Défaut de 50 mΩ ou 100 Ω, excursions de SYS, retrait éventuel à 43 ms|Vérifier la mémorisation puis isoler et diagnostiquer le faisceau|
|54 ms|Retenir J4 à zéro|Vérifier le contact indépendamment, car U1 tire déjà cette ligne à zéro. Contrôler J5 sous 350 mV|
|55 à 57 ms|Tirer J7 à zéro puis le relâcher|Mesurer le niveau bas puis le retour haut sur la carte|
|58 à 59 ms|Maintenir J4 jusqu’à confirmation de J7 haut|Si une mesure manque, couper l’émulateur et interrompre l’essai|
|59 à 84 ms|Libérer J4 après autorisation|Contrôler SYS_V sur J3. La réinjection sur défaut persistant est une épreuve de simulation|

## Résultats et limites

Dans les 32 cas de commande correcte, ON reste sous 5,36 mV pendant la fenêtre mesurée de 55 à 58,99 ms. RAZ descend sous 16 mV et remonte au moins à 3,2 V. À 84 ms les 16 départs sains sont réalimentés et les 16 défauts persistants ont recoupé, avec jusqu’à 239,12 µJ dissipés dans le défaut après libération. **Ce résultat ne démontre ni l’arrêt de la caméra ni la tenue thermique.** Le départ alimente une charge équivalente et le bouton est représenté par 420 Ω.

|Panne de commande|Effet simulé|
|---|---|
|J4 ouvert|ON dépasse 350 mV dans 32 cas sur 32. SYS_V dépasse 1 V avant libération prévue dans 12 cas|
|J7 ouvert|32 départs restent bloqués|
|J7 maintenu bas|Avec défaut permanent, une seule mémoire haute sur 16 à 84 ms. Jusqu’à 977,74 µJ après libération. Cet instantané ne mesure pas une fréquence de répétition|

Les contacts valent 50 Ω fermés et J7 porte 100 pF. Le modèle efface immédiatement la mémoire sous 0,4 V si la détection est inactive. Il ne valide ni une impulsion minimale ni les fenêtres internes du composant. Les essais suivants doivent surveiller directement RUN, EN et V33 pendant le réarmement et vérifier une remise en service uniquement sur nouvelle commande. Aucun redémarrage périodique ne doit être autorisé.

## Reproduire

Depuis ce dossier, lancer `python3 banc.py`, simuler [service100.cir](service100.cir) en batch LTspice 26.2.1 puis lancer `bash verifier.sh` avec KiCad 9 et pcbnew. Le script peut aussi relire le journal livré. Voir [mesures](service100.csv), [synthèse](bilan.txt), [contrôle des connexions](controle.txt), [ERC](erc.rpt), [DRC](drc.rpt) et [projet](KiCad/Depart.kicad_pro). Les deux vias ajoutés acheminent RAZ au dos sans modifier les pistes de mesure. Les 18 positions achetées reprennent 12 codes du [catalogue](catalogue.csv). Les contacts du banc ne font pas partie du boîtier.
