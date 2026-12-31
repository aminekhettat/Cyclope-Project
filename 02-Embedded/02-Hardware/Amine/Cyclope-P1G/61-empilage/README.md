# F9 · Empilage réel et dimensionnement de la paire USB

**Réserver la carte 61 à la comparaison.** Sur l’empilage standard JLC08101H-3313, porter le jeu entre les bords de 100 à 125 µm rapproche les impédances calculées de 90 Ω. La dispersion exploratoire atteint encore 79,1 à 101,4 Ω pour une cible de 81 à 99 Ω. La variante 1080A à 125 µm ne garde que 0,15 Ω de marge basse. Comparer un jeu supérieur avant de choisir le stratifié.

[Carte témoin KiCad](KiCad/Standard/Principal.kicad_pro) · [Comparatif](comparatif.csv) · [Dix contrôles KiCad](essais_kicad.csv) · [160 simulations LTspice](transmission.csv)

## Lire les données de fabrication

Le [calculateur de JLCPCB](https://jlcpcb.com/pcb-impedance-calculator) a fourni les [cinq constructions](fabricant.csv) le 31 décembre 2026 pour FR4 rigide, huit couches, 1 mm, 1 oz extérieur et 0,5 oz intérieur. Après sélection de L6, 90 Ω différentiels non coplanaires et références L4/L7 puis L5/L7, les épaisseurs étaient visibles et la largeur calculée est restée en attente. Toutes les valeurs électriques présentées ici sont nos estimations. Les [constantes diélectriques indicatives de JLCPCB](https://jlcpcb.com/impedance) et le [guide ESP32-S3](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html#usb) fixent les entrées de calcul et la cible.

La construction est symétrique. De la face avant au centre, on trouve cuivre 35 µm, préimprégné externe, cuivre 15,2 µm, cœur, cuivre 15,2 µm, préimprégné interne, cuivre 15,2 µm puis la moitié du cœur central. Les doubles préimprégnés de même nature sont additionnés. Pour 3313, le cumul vaut 967,6 µm hors masque. Le fabricant affiche 0,97 ±0,10 mm fini. Réserver la cote haute dans les calculs mécaniques. La géométrie des composants reste celle de 60. La maquette à 1 mm ne démontre pas la compatibilité aux extrêmes.

## Pourquoi deux modèles pour un seul trajet ?

La projection des deux axes sur L5 traverse tantôt une zone VIO, tantôt BAT, tantôt un espace sans zone. D− comporte 296 points sans zone sur 648. Sur L4, il en reste 52 sans zone V33. Ces [observations](opposition.csv) excluent les pistes individuelles. In6, soit L7, garde la [masse sous la bande contrôlée](reference.csv) pour les 35 728 points testés. Des dégagements subsistent aux extrémités. Les deux modèles remplacent le cuivre supérieur par une surface équipotentielle continue à L5 ou à L4. Aucun ne capture toutes les discontinuités de la carte.

[Le solveur](champ.py) résout la section transverse en mode impair. Un conducteur est à +1 V, son symétrique à −1 V. Le plan médian et les plans de référence sont à zéro. La frontière latérale éloignée est isolante. Les conductances du maillage dépendent de la permittivité et de la géométrie. La capacité linéique C est déduite de l’énergie et vérifiée par la charge des nœuds de la piste. Le même calcul dans le vide donne C₀. En approximation quasi-TEM, Zdiff = 2/(c √(C C₀)) et le délai linéique vaut √(C/C₀)/c. Les conducteurs ont une section rectangulaire. Le verre tissé, les flancs gravés, les pertes et les effets 3D ne sont pas modélisés. Les tangentes de pertes par défaut de KiCad ne sont pas des données fournisseur.

|Jeu sur 3313|L5 et L7|L4 et L7|Sensibilité globale|
|---|---:|---:|---:|
|100 µm|82,14 Ω|88,78 Ω|75,35 à 96,60 Ω|
|125 µm|85,68 Ω|93,70 Ω|79,07 à 101,40 Ω|

Le [raffinement du maillage](dispersion.csv) de 2,5 à 1,25 µm déplace les deux valeurs nominales à 125 µm de moins de 0,2 Ω. Les [scénarios de dispersion](marges.csv) changent la largeur de ±10 µm à entraxe constant et toutes les permittivités de ±5 %. Ces variations sont des hypothèses internes. Le jeu vaut alors 115 ou 135 µm autour de 125. Les coudes et sorties des pastilles ne conservent pas le jeu nominal.

## Tests et actions

- KiCad 9 vérifie par [copies temporaires](variantes.py) les cinq constructions pour chaque géométrie. La variante livrée déplace uniquement des segments de D− sur In5. Zéro défaut ERC, DRC, parité ou liaison manquante. Les contrôles portent sur le cuivre et la connectivité. L’impédance doit encore être confirmée par le fabricant. Les [distances](ecarts.csv) utilisent le même empilage 3313 pour les deux tracés. Le décalage géométrique maximal de 4,82 mm et les [retours au-delà de 1 mm](traversees.csv) restent à réduire.
- [LTspice](lignes61.cir) attribue aux sections In5 la moitié de Zdiff par ligne et le délai calculé. Les autres segments restent à 45 Ω et 6 ps/mm. Chaque modèle reçoit les deux orientations, deux fronts et deux charges de via. Le pire décalage de 20,08 ps sur le témoin 61 renseigne sur les fronts simulés. Il ne valide ni le mode commun réel ni l’œil USB. Garder ES4 et IN8 ouverts.
- Exécuter python3 champ.py, python3 coins.py, python3 limites.py puis python3 comparer.py avec NumPy et SciPy. Lancer lignes61.cir en batch dans LTspice et bash verifier.sh avec pcbnew et Shapely. Les essais de réception doivent inclure le coupon d’impédance, les deux orientations du câble et le contrôle ESD du lot 02.
