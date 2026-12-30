# F2 · Distribuer la puissance de la batterie

**Choix pour la prochaine itération de routage** — Réserver un couloir de cuivre à BAT sur In3 et conserver In1 et In4 pour la masse. Le plan complet donne la meilleure chute de tension. Le couloir libère une partie de la couche pour les signaux lents. La solution quatre couches reste le témoin économique. Aucune des trois cartes ne peut partir en fabrication.

## Expérience contrôlée

Même placement, mêmes signaux externes que le [profil fin](../30-liaisons/README.md). Remplacer le détour de BAT entre J3.1 et U101.2 par deux accès traversants et un plan. TP12 constitue une dérivation de mesure. Chaque variante passe ERC, géométrie DRC et parité, avec **112 connexions manquantes** après remplissage. Les rapports portent le nom des variantes.

|Variante KiCad et indice LTspice|BAT|Chute BAT maximale|Minimum U101.2|Puissance crête du trajet|Chute plan V33 à 500 mA, pire cas|
|---|---|---:|---:|---:|---:|
|0 · Profil fin du lot 30|Pistes externes|278,34 mV|2,892 V|418 mW|non recalculée|
|[1 · Partage](KiCad/Partage/Principal.kicad_pro)|In2 divisé avec V33|71,74 mV|3,098 V|108 mW|5,21 mV|
|[2 · Couloir](KiCad/Couloir/Principal.kicad_pro)|Bande In3|71,74 mV|3,098 V|108 mW|3,16 mV|
|[3 · Plein](KiCad/Plein/Principal.kicad_pro)|Tout In3|46,28 mV|3,124 V|69 mW|3,16 mV|

La réduction atteint 74 % avec le couloir. Examiner aussi le [retour des signaux](references.csv). Sur B.Cu, CPCLK survole 2,57 mm de vide dans V33 partagé contre 0,85 mm dans la masse In4. Ce calcul projette les axes et inclut les antipastilles. Il ne prouve ni l’impédance ni la continuité du retour autour des vias. Ajouter et contrôler les vias de masse de transition. Confirmer l’empilage réel, la largeur USB et le prix avec les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/) et le [calculateur d’impédance](https://jlcpcb.com/impedance). L’épaisseur de 1 mm est une hypothèse mécanique.

## Comprendre et reproduire

1. Sur une copie, lancer `python3 essais.py` depuis ce dossier avec KiCad 9.0.8 et pcbnew. La zone interdite de l’antenne U4 doit couvrir toutes les couches de cuivre. Toute modification de carte impose de refaire les étapes suivantes.
2. Lancer `python3 plans.py` puis `python3 references.py` avec NumPy, SciPy et Shapely. Chaque cellule carrée de cuivre conduit vers ses quatre voisines. Imposer 1 V et 0 V sur deux disques de rayon 0,2 mm centrés sur les vias. La résistance en carrés vaut l’inverse du courant calculé pour une résistance unitaire par carré. Le script contrôle une bande de dix carrés. Voir les [résultats aux pas de 100 et 50 µm](plans.csv). Le modèle ignore la concentration réelle du courant à la jonction du fût. Les vias V33 retenus sont en (115,40 et 79,83) et (86,95 et 64,05) mm.
3. Lancer `python3 modele.py`, simuler [distribution31.cir](distribution31.cir) en batch sous LTspice 26.2.1, puis lancer `python3 resultats31.py`. [144 points](distribution31.csv) couvrent quatre variantes, deux températures de cuivre, deux épaisseurs externes et trois facteurs de section pour trois courants. Le témoin 0 réutilise le plan V33 du cas 2 à titre indicatif uniquement.
4. Le cuivre à 20 °C vaut 17,24 mΩ par carré divisé par son épaisseur en µm. Compter 4,966 mm externes de largeur 0,24 mm, 18 µm internes, deux fûts de 1 mm à diamètre 0,20 mm et métallisation 18 µm. Au pire, appliquer 1,5 A à 70 °C cuivre, 25 µm externes et facteur 0,8 sur les sections planes. Ces hypothèses ne valent pas tolérances garanties.
5. Pour vérifier le modèle, utiliser un émulateur de cellule à 3,5 V et 220 mΩ série. Mesurer en Kelvin la chute J3.1 vers U101.2 à 280 µs, enregistrer le courant et mesurer séparément le retour. Le modèle exclut le connecteur, la régulation, les pertes de masse et le vieillissement. Il ne valide ni le seuil de coupure, ni l’autonomie, ni la température de peau.
