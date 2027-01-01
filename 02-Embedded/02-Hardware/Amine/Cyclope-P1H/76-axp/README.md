# H76 · Démarrage autonome et découplage de l’AXP2101

**Priorité d’implantation** — réserver les deux condensateurs de 22 µF près de U1.34 avec leur retour de masse court. Conserver 1 µF près de BAT. La comparaison ne justifie pas d’ajouter systématiquement un 100 nF sur VSYS. Aucun changement de nomenclature. Le [profil usine et les dix broches en défaut ERC](profil.md) restent bloquants pour le schéma.

[Exigences](exigences.md) · [Affectations HW et ESP32](../53-integration/branches.csv) · [AMDEC](AMDEC.csv) · [Protocole avant branchement](profil.md)

## Témoin KiCad et objectif de placement

Les [distances](placement.csv) sont prises entre centres de pastilles de même net en projection. C1 est à 1,85 mm de BAT. C2 est à 7,43 mm de VSYS sur la face de U1 et C3 à 2,76 mm sur l’autre face. La fiche du composant demande un placement proche, sans seuil de distance utilisable pour accepter la carte. Vérifier la boucle complète, les vias et le plan de retour sur la future implantation. Ne pas couper la référence des signaux rapides pour rapprocher les condensateurs.

Les [voisins](voisins.csv) indiquent C7 près de VIN de U3 et C20 près de VIN3 et VIN4 de U1. Les deux 100 nF sont à plus de 7 mm de U1.34. Garder leur fonction d’origine. Un 100 nF supplémentaire utiliserait la référence existante C1525 au format 0402, une pièce et deux soudures supplémentaires. Le gain doit être démontré sur le circuit réel.

## Sensibilité des boucles

[Calcul indépendant](reference.py) sur 81 couples de scénarios, avec et sans branche locale. Source 3,5 V derrière 80 mΩ et 30 nH, appel de 858 mA pendant 3 µs, temps de montée et de descente de 20, 100 ou 500 ns. Chaque branche principale utilise 1, 4 ou 8 nH et une ESR de 12 mΩ. Les deux capacités effectives identiques valent 8, 15 ou 22 µF pour explorer la perte de capacité. Option locale de 100 nF, 0,5 nH et 20 mΩ. Ces valeurs sont des hypothèses de sensibilité. Le courant de stress est appliqué directement à VSYS. Le modèle ne représente ni la régulation interne de U1 ni le courant d’entrée réel du TPS63802.

L’état contient les courants de branche, les écarts de tension des condensateurs, le courant appelé et sa pente. La conservation du courant donne le courant de source en sommant les branches et la charge. L’inductance commune couple toutes les dérivées. La résolution par exponentielle matricielle progresse par pas de 1 ns avec changement de pente aux quatre limites de la rampe. Les deux côtés des ruptures de pente sont évalués.

|Inductances en nH|Front en ns|Écart maximal sans ajout en mV|Avec ajout en mV|
|---|---|---|---|
|1 et 1|20|66,46|68,64|
|8 et 1|20|66,57|74,47|
|4 et 4|20|85,70|110,38|
|8 et 8|20|156,78|151,52|
|8 et 8|100|66,84|82,18|

Le [tableau complet](sensibilite.csv) prend la plus grande excursion absolue autour de 3,5 V sur les trois capacités. La branche locale améliore 52 des 81 scénarios calculés. Selon la combinaison elle aggrave le pic de 24,67 mV ou le réduit de 26,40 mV. Réduire les deux inductances de 8 à 1 nH abaisse la pire excursion sans ajout de 156,78 à 66,46 mV sur le front rapide. Le placement des deux 22 µF offre donc la première piste à tester. Vérifier capacité sous polarisation et température, courant de retour partagé, impédance et fronts réels avant validation.

## Contrôle numérique

- [Premier banc](boucleH76.cir) en intégration trapézoïdale, sans branche locale. [73 transitoires complets extraits](boucleH76.csv) au moment du relevé. Le processus a ensuite pris fin avec le code 143, sans journal final après le cas 73. La cause de la fin du processus reste indéterminée. Les oscillations au changement de pente conduisent à un désaccord atteignant 214,35 mV avec la référence. Ce banc est exclu du dimensionnement. Les chiffres sans ajout dans le tableau proviennent du calcul indépendant seul.
- [Second banc](procheH76.cir) avec branche locale et intégration Gear, pas maximal de 1 ns, résistance série par défaut des inductances explicitement annulée. Les [81 transitoires](procheH76.csv) sont terminés et les mesures du [journal](procheH76.log) ont été recoupées avec les traces. Écart maximal de 0,072 mV sur les extrema face à la solution indépendante du même circuit. Les deux bancs changent simultanément de méthode et de modèle. Comparer les variantes physiques uniquement au sein du calcul indépendant.
- [Protection UVP](profil.md) vérifiée séparément sur 64 cas comportementaux. Aucun modèle constructeur de la séquence interne n’est utilisé. La disponibilité des composants, la tenue thermique et le comportement avant firmware restent des validations distinctes.

## Reproduction

Dans ce dossier, lancer `python3 -B controle.py` pour contrôler les CSV et journaux archivés. Pour régénérer les données, travailler sur copie. KiCad avec pcbnew et kicad-cli est nécessaire pour `broches.py` et `kcontrole.py`. Exécuter `reference.py` avec NumPy et SciPy puis `synthese.py`. LTspice 26.2.1 en mode batch produit les fichiers log et raw du même nom que chaque circuit. Extraire les trajectoires terminées par `python3 -B traces.py chemin/procheH76.raw` et de même pour boucleH76. Le premier calcul peut demeurer incomplet. Les fichiers raw restent locaux. Pour relire les essais, les CSV suffisent avec les deux journaux complets, sans relancer les simulations. Le contrôle teste aussi le décodage de 131 072 configurations DCDC, 23 bits ou champs isolés et cinq rejets de données invalides.
