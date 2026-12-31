# 99 · Protéger le faisceau si un condensateur tombe en panne

**Décision de revue** — Poursuivre les essais avec Double. Les deux circuits sont des cartes de test indépendantes, sans modification de la carte principale. Les risques IN55 et IN56 restent ouverts.

Le shunt de 1 Ω transforme 25 mA en 25 mV. Entre les deux entrées de mesure, un condensateur seul en court-circuit annule cette tension différentielle au niveau du comparateur du [lot précédent](../98-filtrage/README.md). Avec deux capacités en série, la seconde bloque encore le courant continu. Une rupture supprime en revanche le filtrage de cette branche. Double ajoute une deuxième branche en parallèle.

|Montage avec R7 et R8 de 68 Ω|Capacité nominale intacte, puis après ouverture, puis après court-circuit|Départs refusés sur ouverture|Fuite 100 Ω coupée en 5 ms sur condensateur en court-circuit|
|---|---|---|---|
|[Série](Serie/Depart.pdf) 2 × 22 µF C45783|11 / 0 / 22 µF|4 sur 16|14 sur 16, les deux autres avant 6 ms|
|[Double](Double/Depart.pdf) 4 × 10 µF C15850|10 / 5 / 15 µF|4 sur 32|32 sur 32|

Les essais sans panne du filtre passent sur les deux cartes. Sans fuite et après ouverture, Série finit verrouillée dans 8 cas sur 16, Double dans 4 sur 32. Les permutations symétriques ne sont pas des échantillons indépendants. Avec Double, le défaut de 100 Ω reçoit jusqu’à 401 µJ lors d’un court-circuit d’un condensateur. Aucune conclusion thermique sur cette seule intégrale. Un pont sur le shunt neutralise toujours la mesure.

## Lire les preuves

- [Synthèse](bilan.txt), [Série](serie.csv) et [Double](double.csv). Les 120 et 216 cas croisent deux tensions, deux ensembles de tolérances corrélées, deux charges bouton, trois résistances de défaut et chaque panne simple. Panne 0 désigne le filtre intact, 1 à 4 une ouverture de C4 à C7 à 20 pF, 5 à 8 un court-circuit à 50 mΩ. Capacités entre 70 et 110 %, ESR 20 mΩ. Les modèles comportementaux du [lot 98](../98-filtrage/README.md) utilisent un dépassement continu du seuil, sans reproduire les fenêtres internes de l’INA300.
- À 23 ms, exclure les coupures précoces du dénominateur de détection. À 24 ms injecter 50 mΩ, 100 Ω ou 1 GΩ. Lire la mémoire à 29 et 29,99 ms. Faire varier SYS dès 30 ms, retirer le défaut à 43 ms, renouveler les transitions puis lire à 55 ms. Les 208 coupures sur défaut après démarrage restent mémorisées. Le bouton simulé est une charge de 420 Ω. U1.6 reste sur SYS et aucun chemin de réarmement ne rejoint le bouton. Le prochain essai doit dissocier réarmement et commande de marche.
- [Cuivre Série](Serie/Cuivre.png) et [Double](Double/Cuivre.png). Double ajoute 2,4 mm de largeur et deux placements. Les pistes PLUS et MOINS restent sur la face avant sans via et mesurent 8,949 et 8,815 mm avec dérivations. ERC et DRC avec parité du schéma sans violation sur les deux coupons. Les [prix Série](Serie/catalogue.csv) et [Double](Double/catalogue.csv) proviennent des fiches JLCPCB citées, hors montage et sans réservation.
- Depuis ce dossier, lancer `python3 bancs.py`, exécuter chaque fichier .cir en mode batch LTspice 26.2.1, puis `bash verifier.sh` avec KiCad 9 et pcbnew. Ce dernier régénère les cartes et lit les journaux fournis. Pour actualiser le stock depuis chaque sous-dossier, exécuter `python3 ../catalogue.py DOSSIER` avec les pages HTML nommées par code JLCPCB.
