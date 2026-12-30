# F3 et F6 · Place disponible autour de la caméra

**Conserver les deux SN74AXC8T245PWR pour le premier placement.** Si le routage échoue par manque de surface, la variante RJW est prête à être comparée. Les prix publics du relevé donnent un supplément de 19,50 USD par paire en comparant les bornes basses. Le gain de place doit donc être démontré sur le PCB complet avant de changer la nomenclature.

|Boîtier TI|Référence JLCPCB|Disponibilité lue|Surface KiCad par pièce|Conséquence|
|---|---|---|---:|---|
|PW, TSSOP|[C882718](https://jlcpcb.com/partdetail/C882718)|En stock au lot 26|63,08 mm²|Pas de 0,65 mm, contrôle visuel des pattes|
|RHL, VQFN|[C2677358](https://jlcpcb.com/partdetail/C2677358)|Épuisé au relevé|Non étudiée|Écarté avant conception|
|RJW, UQFN|[C2859949](https://jlcpcb.com/partdetail/C2859949)|En stock au relevé|14,13 mm²|Pas de 0,40 mm et plan différent|

[Relevé des deux alternatives](catalogue.csv) · [Prix de référence](../26-commande/catalogue.csv) · [Brochage](plages.csv) · [Schéma du banc RJW](Interface.pdf)

## Lire la variante

Selon le [tableau 4-1 et le dessin RJW0024A de TI](https://www.ti.com/lit/ds/symlink/sn74axc8t245.pdf), VCCA passe de 1 à 24 et DIR1 de 2 à 1. Les autres numéros diminuent aussi de un. La comparaison porte sur les 136 broches connectées des deux bancs exportés par KiCad. Le numéro de composant U1 ou U2 du banc correspond à U301 ou U302 de la carte principale. Ne pas remplacer seulement le champ Empreinte.

Le contour de dégagement nominal mesure 2,90 × 4,90 mm. KiCad 9 mesure 14,1321 mm² pour le polygone utilisé par le contrôle. Deux substitutions feraient passer l’occupation projetée du [lot 26](../26-commande/README.md) de 84,5 à 78,6 %. Cette opération ne compte pas les couloirs de sortie ni le positionnement des condensateurs.

L’[ERC](erc.rpt) du banc et le [DRC](drc.rpt) de l’empreinte isolée passent. Le pas de 0,4 mm et les plages de 0,2 mm laissent 0,2 mm entre cuivres adjacents. Une ouverture de vernis accrue de 0,04 mm par côté laisse 0,12 mm de pont théorique. Comparer à 0,10 mm selon les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/) pour le cas étudié à 1 oz et vernis vert. Faire contrôler les angles, la pâte, la précision d’assemblage et le traitement des ouvertures sur le dossier de fabrication réel. La carte Plages est un contrôle géométrique sans liaisons.

## Faut-il amortir PCLK ?

Le [modèle LTspice](front27.cir) fait varier la boucle de 1 à 6 nH, le couplage de 0,1 à 1 pF, la charge de 5 à 15 pF et la résistance de sortie entre 20 et 50 Ω. Il explore une sortie logique côté ESP à 3,3 V et une ligne voisine au zéro. Ces parasites sont hypothétiques et ne caractérisent aucun boîtier particulier. Le front de 0,8 ns et les seuils exploratoires de −0,3 à 3,6 V servent à comparer les solutions.

|Résistance ajoutée à la source|Hors fenêtre sur 36|Pic haut|Pic bas|Retard maximal à 75 %|Pic induit maximal|
|---|---:|---:|---:|---:|---:|
|0 Ω|6|3,797 V|−0,497 V|1,13 ns|197 mV|
|22 Ω|0|3,438 V|−0,138 V|1,61 ns|205 mV|
|33 Ω|0|3,337 V|−0,037 V|1,85 ns|207 mV|
|47 Ω|0|3,300 V|≈ 0 V|2,16 ns|207 mV|

[144 mesures](front.csv). Essayer 22 Ω côté sortie du traducteur avant d’augmenter la valeur. Le retard calculé part du passage à 50 % sur la source. Vérifier le temps de maintien avec D0 à D7 sur les deux fronts avant de retenir la valeur. L’amortissement n’améliore pas le pire couplage de ce modèle. Examiner le retour de masse et la longueur parallèle. Aucun composant ajouté à la carte 26 à ce stade.

Pour reproduire, exécuter LTspice en mode batch sur front27.cir puis lancer `python3 format.py` dans ce dossier avec KiCad 9 et pcbnew. Pour renouveler le catalogue, utiliser `python3 ../26-commande/catalogue.py /tmp/catalogue-formats-neuf` dans un cache neuf.
