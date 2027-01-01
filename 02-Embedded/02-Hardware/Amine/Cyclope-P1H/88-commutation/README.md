# H88 · Coupure collective des lignes OV3660

**Décision avant routage.** Écarter le SN74CB3Q16244 de la BOM cible. Le commutateur laisse passer une tension haute insuffisante dans le cas lent. Il ajoute au moins six poses et 131,95 mm² au format disponible. Dans le modèle de défaut le plus rapide, la commande arrive après le début du retour. Conserver H85 à H87 comme références de comparaison. Aucun changement de carte.

[Exigences](exigences.md) · [Brochage](broches.csv) · [AMDEC](AMDEC.csv) · [Coût](budget.csv) · [Catalogue](catalogue.csv)

## Circuit évalué

La [fiche TI SCDS168A, sections 6, 7 et 10](https://www.ti.com/lit/ds/scds168a/scds168a.pdf) décrit quatre groupes de quatre voies. Alimenter le candidat par DOVDD commuté évite de charger en permanence V33 au repos. Relier les quatre OE actifs bas à CONNECT_N avec rappel de 10 kΩ vers DOVDD. L'autorisation nécessiterait un puits indépendant, encore à concevoir et à chiffrer. En service, le rappel consommerait 280 µA à 2,8 V. TI indique ICC de 1 mA typique et 2 mA maximal à 3,6 V, sorties ouvertes ou fermées sans charge. Les valeurs à 2,8 V restent à mesurer.

* Huit données, PCLK, HREF et VSYNC utilisent onze voies. SDA, SCL, RESETB et PWDN utilisent le quatrième groupe. Une voie reste libre. XCLK conserve sa porte H60 et sa résistance candidate de 22 Ω. Placer les rappels et la mise en sécurité de RESETB côté caméra. Vérifier séparément la commande de grille et les diodes de corps de H60.
* Autoriser avant les échanges SCCB seulement si les rails sont valides. Une inhibition pendant l’écriture invalide le mode courant. Le pilote CYCLOPE_GEN3_ESP32CAMSW doit journaliser l’interruption et attendre une nouvelle autorisation avant réinitialisation. La commande de secours doit rester indépendante du pilote.
* Plage VCC de 2,3 à 3,6 V. Ioff à VCC nul et IOZ à 3,6 V valent au plus 1 µA par voie dans les conditions TI. Aucune garantie déduite pendant les rampes. La plage recommandée des voies de données commence à zéro volt.

## Vidéo et commandes

[LTspice, 264 évaluations de fronts](video.csv) et [synthèse](bilan.csv). Les 99 nœuds du banc représentent trois conditions, une liaison directe et une commutée, avec observation supplémentaire en entrée de commutateur. Deux seuils de réception sont appliqués aux mêmes traces. Les lettres d et s désignent respectivement la liaison directe et la voie commutée.

|Cas|DOVDD en V|Z en Ω et vol nappe en ps|Source en Ω et front en ns|Charge ESP en pF|Interrupteur en Ω et pF|
|---|---:|---|---|---:|---|
|0 nominal|2,800|55 / 126|35 / 1|10|6 / 10|
|1 lent|2,716|40 / 468|65 / 2|15|10 / 13|
|2 rapide|2,884|70 / 126|20 / 0,6|8|5 / 10|

Modèle linéaire en π fondé sur la fiche TI. Répartir Cio à parts égales et ajouter 6 ps/mm de longueur témoin H85. Résistances et capacités sont des hypothèses inspirées des points d’essai de TI, sans garantie à chaque tension. Excursion capteur supposée de 5 à 95 %. PCLK de 40 MHz, mesure du haut minimal entre 12 et 14 ns après le début de la simulation, front initié à 2 ns. Un front est compté stable si les deux seuils sont franchis une seule fois et si la fenêtre haute reste valide. Les dépassements électriques sont comptés séparément.

* Au nominal sous V33 de 3,465 V, le dernier franchissement passe de 1,657 à 3,120 ns. La marge haute commutée atteint 60,7 mV.
* Au cas lent sous 3,3 V, il reste 9,7 mV et 2,75 ns avant la fin de demi-période, hors incertitudes de synchronisation. Sous 3,465 V, déficit de 114 mV dans la fenêtre commutée. Même après établissement complet, 0,95 × 2,716 = 2,580 V reste inférieur au seuil de 2,599 V. Réduire la fréquence seule ne suffit pas.
* Au cas rapide, les onze entrées du circuit passent sous zéro. Quatre sorties sortent de la fenêtre de tri ESP. L’excursion minimale de −0,498 V est une alerte du modèle sans clamps. Ces essais ne prouvent ni le courant d’injection réel ni la tenue de l’ESP.

[Commandes en drain ouvert](commandes.csv). Avec 1,5 kΩ à +1 %, 13 pF ajoutés et DOVDD de 2,716 V, la montée de 10 à 90 % atteint 294 ns à 75 pF externes, 444 ns à 120 pF. À 75 pF, temps de 30 à 70 % de 113 ns et franchissement du VIH maximal à 417 ns. Les 300 ns de H85 sont un critère interne sur 10 à 90 %. Un rappel interne parasite de 45 kΩ à la masse dégrade la montée à 331 ns. À 10 kΩ, le haut manque de 243 mV. Vérifier aussi ACK et direction inverse sur matériel.

## Coupure après perte de V33

[Résultats corrigés](retours.csv). V33 initial de 3,3 V sur 16 µF, DOVDD maintenu à 2,884 V. Détection idéale à 3,05 V calculée sur la décharge résistive avant conduction. Rappel de 10 kΩ, capacité de commande de 30 pF dont 20 pF pour les quatre OE et 10 pF supposés de liaison. Ajouter 8 ns après franchissement de 2 V, hypothèse fondée sur les valeurs tabulées TI. La réserve est la différence entre le temps d’atteinte de 2,584 V et celui d’isolement. Pour 6 Ω, le franchissement théorique dépasse la durée du transitoire et provient du calcul RC.

|Charge|Latence du détecteur|Réserve|Pic cumulé avant ouverture|
|---|---:|---:|---:|
|6 Ω|5 µs|+10,55 µs|0 dans ce modèle|
|1 Ω|0,5 µs|+1,79 µs|0 dans ce modèle|
|1 Ω|2 µs|+291 ns|0 dans ce modèle|
|1 Ω|5 µs|−2,71 µs|42,8 mA|
|0,1 Ω|0,5 µs|−597 ns|86,2 mA|

Hypothèses H87 avec 5 Ω supplémentaires par voie et fuite totale imposée de 15 µA à l’ouverture. Les sources idéales et le seuil supposé de 0,3 V servent au tri. Une réserve positive ne valide ni le détecteur, ni les rails caméra, ni la marge thermique. Pour le défaut de 0,1 Ω, moins de 266 ns restent entre détection et conduction. Le seul rappel de commande prend environ 354 ns. Diminuer sa résistance accroîtrait le courant permanent et laisserait les marges vidéo inchangées.

**Traçabilité.** Le premier banc coupureH88 avait un nœud io local non alimenté, les cinq commandes restaient à zéro. Résultats exclus. Le banc isoH88 corrigé transmet explicitement io au sous-circuit. Les cinq instants d’ouverture sont contrôlés par calcul indépendant à 1 ns près.

## Intégration et reproduction

Le relevé [JLCPCB DGG](https://jlcpcb.com/partdetail/C2674767) donne le boîtier disponible à la consultation. Le [DGV compact](https://jlcpcb.com/partdetail/C2674769) est signalé indisponible. Avec quatre 22 nF 0402 et un rappel, estimation de 1,41 à 2,38 USD hors assemblage et détection. La projection H60 passerait de 114 à 120 poses au minimum.

[Coupon KiCad](drc.csv) sur quatre couches, pastilles TI DGG0048A de 1,5 × 0,3 mm, entraxe des rangées de 7,5 mm et pas de 0,5 mm. Aucun écart cuivre à 0,15 ou 0,20 mm sur cette empreinte isolée. [Témoin P1E](kicad.csv) avec dix erreurs ERC connues, DRC et parité sans erreur. Le coupon ne valide pas un placement complet.

Sur copie, exécuter `python3 banc.py`, lancer busH88, odH88 et isoH88 sous LTspice 26.2.1 au format RAW standard, puis `python3 mesures.py DOSSIER_RAW`. Conserver le relevé prix daté pour reproduire le budget. Exécuter `/usr/bin/python3 empreinte.py`, `python3 ../80-reprise/kcontrole.py` et `python3 -B controle.py`. Le script catalogue.py prend un dossier cache pour une nouvelle consultation.
