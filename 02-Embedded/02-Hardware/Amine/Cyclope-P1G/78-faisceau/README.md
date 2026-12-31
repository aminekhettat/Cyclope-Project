# F5 à F8 · Câbler les deux faces de la carte de commande

**Essai sur gabarit proposé.** La réservation droite de nappe du lot 77 ne rejoignait pas les pastilles verticales de la principale. La variante remplace ce volume par six fils et prolonge les quatre fils du chien de garde. Les deux ouvertures de la cloison sont conservées. Les 202 composants achetés du [lot 77](../77-parasites/ensemble.csv) restent inchangés. Les dix fils et les dispositifs de maintien sont à chiffrer séparément.

[Assemblage Blender](Cyclope-Cablage.blend) · [Carte principale](../77-parasites/KiCad/Marge/Principal.kicad_pro) · [Touches](../77-parasites/KiCad/Touches.kicad_pro) · [Table de câblage](liaisons.csv)

![Parcours des dix fils avec broches et longueurs](faisceau.svg)

## 1. Contrôler le câblage

Chaque conducteur supérieur relie deux broches de même numéro. J5 se trouve au dos de la principale et J1 sur la face des boutons. Vérifier les numéros après retournement des cartes. Les quatre arrivées inférieures sont au verso des touches. TP46 est sur la face avant de la principale. La sortie de TP21 contournerait la résistance série et reste interdite pour ce montage.

Le [contrôle pcbnew](controle.py) lit les deux circuits du lot 77 et compare réseau, face, ouverture du masque et coordonnées des extrémités dans le plan des cartes. Les dix correspondances passent. Rapports KiCad de la principale [ERC](Principal-erc.rpt) et [DRC avec parité](Principal-drc.rpt), puis des touches [ERC](Touches-erc.rpt) et [DRC avec parité](Touches-drc.rpt). Les fils externes ne font pas partie du DRC.

## 2. Vérifier le passage

Le premier trajet de MR_N coupait la réservation supérieure. Le trajet final passe dessous. Les [axes](axes.csv) emploient des raccords circulaires échantillonnés. Le plus petit rayon calculé est de 1,62 mm. Pour les diamètres de 0,44, 0,64 et 0,84 mm, aucune intersection de surfaces détectée entre les fils ni avec les volumes voisins hors terminaisons. Voir les [30 contrôles](passage.csv). Le plus grand diamètre représente une surépaisseur radiale de 0,20 mm sur le modèle de travail. Cette exploration ne couvre pas toutes les déformations simultanées.

Les douze terminaisons J5 et J1 ont des volumes réservés, vérifiés au diamètre nominal. Les quatre petites pastilles TP de 0,6 mm restent des points de test à adapter au soudage. Valider dénudage, rayon admissible du fil acheté, compatibilité du flux et résistance à l’arrachement. Les longueurs d’axe excluent la réserve de montage. Monter les cartes ensemble sur un gabarit avant de fermer la coque. Prévoir un maintien isolant côté cloison sans transmettre d’effort aux pastilles. Le passage par la cloison ne prouve aucune étanchéité. Vérifier aussi la portée radio avec le faisceau proche de l’antenne.

## 3. Comprendre la perte de surveillance

Le [banc LTspice](retours78.cir) fait varier alimentation, contact et appui pour sept états. Les résistances prennent les longueurs arrondies au mm supérieur, 0,65 Ω/m supposé et 0,05 ou 2 Ω par extrémité. La demande d’arrêt est forcée. Modèle de sortie de 45 Ω autorisé au-dessus de 2,7 V, avec une charge équivalente et 200 nF. Les circuits internes en sous-tension, diodes de protection et inductances ne sont pas représentés. Le courant de retour éventuel par WDI traverse le rappel et le GPIO figé à zéro.

|Retour ou coupure|Arrêt et retour au repos corrects|Bouton reconnu|
|---|---:|---:|
|Quatre masses présentes|16/16|16/16|
|Sans J12|16/16|16/16|
|J12 seul|16/16|16/16|
|J1.6 seul|16/16|16/16|
|Toutes masses absentes|0/16|8/16|
|V33 interrompu|0/16|16/16|
|MR_N interrompu|0/16|16/16|

[Journal](retours78.log) · [112 mesures](retours.csv) · [Critères](bilan.py). MR_N doit dépasser 70 % de SYS avant et après l’ordre et rester sous 30 % pendant la demande. Les seuils de travail du bouton sont 0,84 et 1,96 V sur 2,8 V. Le minimum d’alimentation du modèle vaut 2,965 V avec un seul retour J1.6. Aucune conclusion sur les autres retours seuls ou les transitoires réels.

**IN32 ouvert.** Un bouton qui répond ne prouve pas que le chien de garde peut couper. Sur faux pack, enregistrer V33 local, WDO, TP44, EN et la tension sur l’entrée du verrou. Interrompre séparément chaque conducteur, puis geler l’ESP32-S3. Vérifier l’arrêt, le maintien hors tension en branchant le chargeur et le redémarrage uniquement sur action volontaire. Répéter après traction, vibrations et humidité. Étudier une sortie exigeant une autorisation continue pour conserver la marche et traiter le démarrage sans boucle de réallumage.

Rejouer le fichier .cir sous LTspice 26 puis lancer bash verifier.sh depuis ce dossier avec Blender 5, KiCad 9 et pcbnew. Le fichier Blender du lot 77 reste intact.
