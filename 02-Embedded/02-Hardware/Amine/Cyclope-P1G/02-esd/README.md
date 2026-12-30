# 02 · Immunité aux décharges électrostatiques

**Résultat du 30 décembre 2026.** La variante C est retenue pour le prochain essai de routage. Elle améliore le retour des boutons sans ajouter de via en pastille. Les cinq lignes [ES1 à ES5](AMDEC-ESD.csv) complètent les 48 scénarios de la revue. Les notes d’occurrence 4 et 5 décrivent une exposition plausible à la manipulation, avec priorité aux boutons souvent touchés. Les notes de non-détection 8 et 9 traduisent l’absence d’essais système et de recherche de dommage latent. Aucune clôture avant VE1 à VE4 sur matériel représentatif.

## Comprendre l’effet du routage

La tension locale dépend de la tension de la TVS et des termes R × I et L × dI/dt. Pour une montée de 30 A en 1 ns, **1 nH ajoute 30 V**. Diminuer uniquement la résistance apporte peu sur ce premier front. La [note TI SLVA680A](https://www.ti.com/lit/an/slva680a/slva680a.pdf) explique l’intérêt de placer la protection sur le trajet d’entrée et de raccourcir son retour.

Le [premier banc](retour.cir) fait varier la polarité, la résistance dynamique fictive et l’inductance de retour. Les 20 cas de [retour.csv](retour.csv) donnent environ 9 à 120 V de rebond pour 0,3 à 4 nH. Le courant imposé reprend les ordres de grandeur d’une [forme historique illustrée par TI](https://www.ti.com/lit/ug/slvu917/slvu917.pdf). Il ne reproduit ni un arc, ni le deuxième pic calibré de l’édition en vigueur, ni la répartition des courants dans l’appareil.

Le second banc utilise les résistances issues du cuivre KiCad à 20 °C supposé de 35 µm, maille de 10 µm. Les 64 combinaisons couvrent quatre cartes, huit TVS et les deux polarités. À inductance identique imposée de 1 nH, le terme résistif de D6 passe de 167 à 20 mV sur C. Le pic total du modèle reste supérieur à 43 V. Cette comparaison ne donne aucune tension garantie sur une broche de l’ESP. Il faut relever la boucle complète en incluant vias, plans, blindage, boîtier et zone protégée.

|Retour étudié en mΩ|P1E|A|B|C|
|---|---:|---:|---:|---:|
|D1 · USB D+|3,77|1,61|1,60|1,61|
|D2 · USB D−|3,59|1,66|0,58|1,66|
|D4 · CC2|6,84|3,07|0,71|3,07|
|D5 · USB5|8,13|7,14|7,14|7,14|
|D6 · marche|5,56|5,56|0*|0,68|
|D7 · touche 2|3,90|2,72|2,72|0,60|

La valeur 0* signifie que l’injection et le via idéal se recouvrent. La résistance du via reste inconnue. Les huit diodes et les deux maillages sont dans [resistance.csv](resistance.csv). Le solveur discrétise uniquement les îlots GND de B.Cu, avec pastilles rectangulaires englobantes et potentiel nul sur les perçages. Il ne valide ni le courant admissible, ni l’intégrité du plan In1.Cu. La compétence pcb-current-check est limitée à deux couches. Ce calcul local évite de traiter les quatre couches comme deux faces équivalentes.

## Choix de conception

- **A** élargit 39 segments de masse, de 0,16 mm à des largeurs entre 0,20 et 0,40 mm selon les dégagements. Le nombre de carrés de ces seuls segments passe de 153,46 à 78,22. Ce total ne représente pas une résistance série.
- **B** ajoute deux vias GND. Un via arrive dans la plage de C10 au recto. Le retour commun CC2 et données peut coupler ces voies. Cette variante est écartée pour l’intégration.
- **C** conserve les élargissements et ajoute deux descentes près de D6 et D7, hors des pastilles. Le via historique sous U1.41 proche de D3.2 reste présent. Confirmer remplissage et métallisation avant fabrication selon le [guide JLCPCB](https://jlcpcb.com/help/article/pcb-via-covering). Revoir en priorité le trajet USB5 de D5 et la référence de la paire USB lors de la réimplantation du chargeur.

KiCad 9.0.8, après remplissage des zones et contrôle de parité du schéma, les trois variantes donnent zéro violation DRC et zéro pastille isolée. Les dix erreurs ERC historiques de U1 persistent. Voir les six rapports A, B et C. Aucune dérogation ERC ajoutée. La règle locale d’isolation est de 0,15 mm et les vias traversants mesurent 0,4/0,2 mm. Comparer les règles de perçage, d’anneau et d’assemblage au [procédé JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/) choisi. Un DRC vert ne vaut pas revue usine.

## Plan d’essais ESD produit

La référence de méthode est [IEC 61000-4-2:2025, édition 3](https://webstore.iec.ch/en/publication/68954). Cette norme de base ne fixe pas à elle seule les exigences du produit. Le laboratoire doit confirmer la norme de produit et l’édition applicable, les points accessibles, les niveaux, le nombre de décharges et les critères de performance avant essais. Objectif interne proposé jusqu’à ±8 kV au contact et ±15 kV dans l’air. Effectuer les paliers applicables dans les deux polarités. Prévoir à titre de préparation dix tirs par point et polarité au palier final, cadence à fixer selon récupération et texte applicable. Échantillon sur support représentatif, sans porteur humain. Ne jamais injecter directement sur les contacts internes au seul motif qu’un connecteur existe.

|Essai|Configuration|Observation et critère projet|
|---|---|---|
|VE1 · contact direct|Blindage accessible et pièces conductrices, repos, charge, service puis marche, câble dans les deux sens|Aucune mise en route involontaire, perte de verrou, surchauffe ou reprise de charge hors conditions. Vérifier les deux polarités.|
|VE2 · air|Fenêtre, membrane, fentes, joint, pince et port selon accessibilité avant et après vieillissement|Aucun ordre parasite, aucune image périmée restituée, pas de lésion de l’isolant. Vérifier montage gauche et droite.|
|VE3 · indirect|Plans de couplage horizontal et vertical aux emplacements du protocole, flux actif, transition marche et arrêt|Aucun réveil parasite, aucune consigne trompeuse. Compter pertes de trames et réinitialisations. Toute perte doit être signalée et traitée selon le critère produit retenu.|
|VE4 · après exposition|Rejouer les tests avant et après sur le même exemplaire puis témoin|Comparer courants de fuite et repos, seuils, charge, rails, récupération filaire, viseur et radio. Aucun dommage latent détecté, limites de dérive et incertitudes fixées avant session.|

Consigner montage photographié, révision, série, firmware, schéma de masse, conditions climatiques, générateur et certificats, vérification de forme d’onde, point, polarité, palier, numéro du tir, horodatage et captures. Surveiller EN, RUN, 3,3 V, les trois rails caméra, courant de charge, température, session et âge de trame avec moyens adaptés à la CEM. Suspendre l’essai sur dérive dangereuse. La fiche de la diode et le calcul de ce dossier ne permettent pas de déclarer la conformité.

## Reproduire

Dans ce dossier, utiliser Python avec pcbnew de KiCad 9, Shapely 2.2, NumPy 2.6 et SciPy 1.18. Les répertoires essai-A, essai-B et essai-C sont générés depuis P1E. Les UUID des nouveaux via et pistes peuvent varier. Ouvrir le projet de la copie d’essai, jamais la carte témoin pour appliquer la variante.

```sh
for variante in A B C; do python3 variante.py "$variante" || exit 1; done
python3 cuivre.py
python3 comparer.py
# Lancer LTspice en mode batch sur retour.cir et comparaison.cir
python3 comparer.py extraire
```
