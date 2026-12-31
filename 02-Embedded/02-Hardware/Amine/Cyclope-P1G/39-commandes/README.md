# 39 · Synchronisation côté ESP32-S3

**Étude partielle, fabrication suspendue.** [KiCad](KiCad/Synchro/Principal.kicad_pro) relie U302.3 à GPIO10 et U302.4 à GPIO9. Les entrées CVS et CHS de ce même traducteur restent isolées de J2. Le capteur ne peut donc pas encore synchroniser une image. L’ESP32-S3 et ses affectations sont inchangés.

## Décision de routage

Le passage de PCLK de B.Cu à In5 puis F.Cu libère deux sorties en face arrière. La longueur de cuivre de PCLK est de 5,07 mm, avec deux vias. Les huit bits sont conservés. Une première tentative à 32 connexions ouvertes cumulait 83 violations dont cinq courts-circuits. Elle a été éliminée. La réduction du nombre de connexions ouvertes ne suffit jamais à choisir une carte.

|Contrôle|Résultat|Action|
|---|---|---|
|[ERC](Synchro-erc.rpt), [DRC et parité](Synchro-drc.rpt)|Zéro violation géométrique ou de schéma, aucun écart de parité, 33 connexions ouvertes contre 40 au [lot 38](../38-dvp/README.md)|Reprendre STOP, VBUS, les commandes et les [réseaux ouverts](reseaux.csv). BAT_SCL régresse de une à trois connexions ouvertes|
|[Vias](vias.csv)|259 vias dont 47 dans les pastilles. Marge minimale entre trou et bord de plage de 0,0775 mm sur TP8|Déplacer le via de test ou faire confirmer la tolérance POFV et la planéité. IN8 ouvert|
|[Données](donnees39.csv)|216 cas. Intervalles minimaux de 6,593 ns avant et 7,137 ns après le front de capture|Le modèle de délai du lot 38 ignore les réflexions. Mesurer avec le capteur et sa nappe|

## Comprendre le risque IN7

Le [banc de fronts](fronts39.cir) représente une ligne idéale de 6 ps/mm chargée par 4 ou 12 pF. Les 16 cas par trajet croisent deux impédances de ligne (40 et 60 Ω), deux impédances de sortie (18 et 42 Ω) et deux temps de transition (0,5 et 2 ns). Les vias comptent pour 1 mm chacun. Les seuils de tri de −0,3 et 3,6 V sont des hypothèses d’étude. Le modèle ignore la protection interne, les discontinuités de retour et le couplage.

|Trajet|Minimum en V|Maximum en V|Cas hors fenêtre sur 16|
|---|---:|---:|---:|
|PCLK précédent|−0,223|3,523|0|
|PCLK actuel|−0,328|3,628|1|
|HREF|−0,483|3,783|1|
|VSYNC|−0,750|4,050|3|

Le [balayage série](serie39.csv) ajoute une résistance idéale à la source sur les trois trajets actuels. Sur 48 cas par valeur, 10 Ω laisse un dépassement. Les valeurs 15, 22, 33 et 47 Ω passent le filtre. À 22 Ω, la plage est de −0,074 à 3,374 V et le retard maximal à mi-tension vaut 0,788 ns. À 47 Ω ce retard atteint 1,009 ns. Étudier 22 Ω près de U302 avant toute modification de nomenclature. La carte de ce lot ne comporte aucune de ces résistances. Vérifier les niveaux sur oscilloscope, les marges temporelles et la continuité d’images en activité radio avant de lever IN7.

## Reproduction

Depuis ce dossier, lancer `bash rejouer.sh "$(mktemp -d)"`. Le script reconstitue la carte du lot 38 avant pose, remplace PCLK, réserve les [trajets imposés](sync.txt) puis compare le résultat à Synchro.txt. Le routage travaille au pas de 50 µm et réduit la réserve numérique autour des pistes. Le DRC final conserve 0,10 mm entre conducteurs et 0,20 mm entre trou et cuivre étranger.

Exécuter ensuite `python3 controle.py`, `python3 mesurer.py` puis `python3 modele.py`. Lancer les trois fichiers .cir dans LTspice 26.2.1 en mode batch et analyser les journaux avec `python3 essais.py`. Contrôler les [16 affectations](interfaces.csv) et les [64 cas de référence](fronts39.csv).
