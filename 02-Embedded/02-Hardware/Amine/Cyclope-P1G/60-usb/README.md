# F9 · Rapprochement de D+ et D− sur la couche interne In5

**Retenir 60 comme candidat d’essai.** La géométrie rapproche les deux signaux sur 16 mm et réduit le pire écart de longueur de 44 %. Le prix de cette modification est de onze vias. Garder 59 comme référence pour la comparaison sur banc. Le routage différentiel et la tenue ESD restent à qualifier.

[Ouvrir KiCad](KiCad/Couloir/Principal.kicad_pro) · [ERC](Couloir-erc.rpt) · [DRC et parité](Couloir-drc.rpt) · [Nomenclature](ensemble.csv) · [Maquette compatible](../59-paire/Cyclope-Paire.blend)

![Tracés avant et après](trajets.svg)

## Du besoin aux choix d’implantation

Le [guide USB d’Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html#usb) demande de rapprocher les trajets, de maîtriser l’impédance différentielle à 90 Ω ±10 %, de limiter les traversées et d’assurer la continuité du retour. La carte 59 disperse les deux lignes sous U4. Le nouveau trajet réserve une section commune sur In5, avec un plan GND sur In6. Entre X = 92,15 et 108,15 mm les deux pistes ont 0,10 mm de largeur. Leurs axes sont généralement espacés de 0,20 mm avec de petits écarts dans les coudes.

Un premier raccordement interne laissait 0,75 mm estimé de fût en dérivation vers D1 en face avant. La remontée supplémentaire à (109,60 mm, 76,10 mm) impose de passer par D1 et préserve le chemin direct vers D2. Vérifier [les quatre départs](chemins.csv). Le modèle suppose un PCB de 1 mm et In5 à 0,75 mm du dessus. Les [écarts de longueur](ecarts.csv) dépendent de cette hypothèse.

Le premier contrôle sur l’axe des pistes manquait trois interruptions au bord. Après correction, [les 35 728 projections](reference.csv) sur la bande centrale rencontrent le remplissage de masse. La grille suit l’axe par pas de 10 µm maximum avec onze positions transversales en Y. Elle ne démontre ni l’absence d’un étranglement entre points ni la qualité du chemin de retour. Les [autres tronçons](plans.csv), notamment les transitions, comportent encore des dégagements de plan.

|Critère|59|60|
|---|---:|---:|
|Écart de longueur A puis B en mm|6,18 et 8,55|2,40 et 4,76|
|Pire décalage temporel A puis B en ps|42,15 et 50,29|16,83 et 23,85|
|Pire excursion de mode commun en mV|45,63|20,23|
|Vias D+ et D−|1 et 1|3 et 2|
|Vias carte|307|318|

## Deux essais LTspice

[Transmission, 216 cas](transmission.csv). Le [circuit](paire60.cir) complète le lot 59 en balayant 0,15, 0,6 et 1 pF par traversée. Les 108 couples à paramètres identiques donnent un écart temporel et une excursion de mode commun inférieurs sur 60. Les lignes indépendantes reproduisent les longueurs et les capacités ponctuelles. Elles ignorent l’effet du couplage distribué entre les pistes proches. Ce résultat sert à classer les hypothèses, sans prouver l’impédance ni le diagramme de l’œil.

[Commandes voisines, 144 cas](commandes.csv). Huit vias supplémentaires rétablissent STOP, BAT_SDA, PWDN et IO_RESET_N. RUN_EN contourne la transition de D−. Le [second circuit](voisins60.cir) utilise les [longueurs de cuivre](reseaux.csv), un coût capacitif de 0,08 ou 0,16 pF/mm et des charges de 20 ou 75 pF. Avec couplage imposé de 0,03 à 1 pF depuis une ligne USB, les excursions de 60 atteignent 0,330 mV sur RUN_EN, 140 mV sur STOP, 141 mV sur le reset et 133 mV sur PWDN. La remontée de BAT_SDA de 30 à 70 % atteint 167,14 ns contre 163,05 ns. Le contrôle indépendant utilise 0,8473 RC à 1 % près. Ce banc simplifie les entrées en haute impédance et les retours à la masse. Il ne couvre ni décharge IEC, ni perte de masse ni démarrage du convertisseur.

## Reproduction et réserves

Exécuter paire60.cir et voisins60.cir dans LTspice puis bash verifier.sh avec KiCad 9, pcbnew et Shapely. Les scripts reconstruisent le tracé à partir de la révision 59 et des [segments auxiliaires](liaisons.txt). Les contrôles retrouvent les 16 signaux caméra, les 176 positions de l’ensemble et les mêmes 157 enveloppes sur la carte principale. Aucune modification du composant ESP32-S3, de la caméra ni du boîtier.

1. Obtenir l’empilage huit couches de 1 mm réellement commandable. Utiliser le [calculateur JLCPCB](https://jlcpcb.com/impedance) et son [guide](https://jlcpcb.com/help/article/user-guide-to-the-jlcpcb-impedance-calculator) pour les tronçons internes et externes, avec le cuivre fini, les diélectriques et les plans réels. Reprendre les largeurs et jeux si nécessaire puis mesurer un coupon.
2. Examiner les [retours de masse](traversees.csv) autour des cinq transitions. Deux voisins proches ne démontrent pas un retour continu. Vérifier l’acceptation des [perçages](trous.csv), du remplissage des vias en plage et l’incidence sur rendement et tenue vibratoire.
3. Essayer les deux orientations sur émulateur de cellule puis en maintenance avec instrumentation. Mesurer les rails, les cinq commandes et l’énumération pendant insertion et retrait, puis reprendre VE1 à VE4 sur appareil fermé. ES1, ES4, IN1 et IN8 restent ouverts.
