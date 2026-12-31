# H20 · Intégration de l’ESP32-S3-WROOM-1-N16R8

**Décision en attente.** Conserver U4 C2913202 et son empreinte pour les essais. Aucun gain à attendre d’un raccourcissement arbitraire des plages. Avec la règle P1E de 0,50 mm et un décrochement de 1,45 mm, il existe une position nominale, mais aucune garantie de montage interchangeable aux tolérances étudiées. Aucun fichier de fabrication, schéma, routage, boîtier ni règle projet modifié.

[Jeux](tolerances.csv) · [Contrôles KiCad](bord.csv) · [Contacts](contacts.csv) · [Coupe](Integration.csv) · [Températures LTspice](temperatures.csv) · [Vérifications](bilan.txt) · [AMDEC](AMDEC.csv)

## 1. Recalage sur les contacts

Le [dessin Espressif v1.8](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf), figures 10-1 et 11-1, indique 18 ±0,2 × 25,5 ±0,2 × 3,1 ±0,15 mm, plages périphériques 1,50 × 0,90 au pas de 1,27. Le [STEP constructeur](https://www.espressif.com/sites/default/files/3dmodel/ESP32-S3-WROOM-1_20211021.STEP) contient 234 solides. Les 40 terminaisons nominales de 0,85 × 0,90 se projettent chacune sur une pastille P1E. En largeur, les bords coïncident au nominal. Ne pas interpréter ce constat comme une limite de décalage d’assemblage. Le centre thermique P1E utilise un carré cuivre de 3,90, douze perçages métallisés et neuf ouvertures de pâte. Vérifier remplissage et pochoir avec l’assembleur face à la trame constructeur de 3,70.

Dans Blender, les deux fichiers du 30 décembre donnent des résultats identiques sur les objets analysés. Lecture seule, échelle mm. Pour les coordonnées STEP (x,y,z), appliquer X = 19 + x, Y = 3,30 − z avant brasure, Z = −12,45 + y. La rangée 1/40 est à Z = 5,56, soit 18,01 au-dessus du bas du module. Le centrage utilise les plages KiCad, indépendamment du dessin Fab. La CAO calcule les enveloppes des solides dans les repères des deux scènes, sans résolution de déformation ni simulation de brasure.

|Grandeur|Gabarit du 30 décembre|STEP calé P1E|
|---|---:|---:|
|Extrémité de l’antenne Z|13,25|13,05|
|Jeu haut avec la paroi|0,25|0,45|
|Face du blindage Y|0,10|0,20|
|Distance blindage vers diffuseur|1,10|1,20|
|Surface projetée commune au pad, mm²|240|237|

Le gain de 0,20 en haut concerne le module calé. L’hypothèse mécanique H19 fondée sur le gabarit reste la référence si l’assemblage réel ne suit pas le STEP.

## 2. Essais de contour et tolérances

Le [contrôle H19](../19-monocarte/README.md) élimine le rectangle strict. H20 étudie sept extensions de largeur 18 mm en X, toujours sur une seule carte quatre couches. Pour chaque extension, deux DRC avec parité sur copies temporaires, d’abord la règle P1E, puis le jeu géométrique de la rangée basse comme seuil de sensibilité. La seconde passe utilise un seuil global **sur copie uniquement**. La première identifie par UUID les seuls objets en cause, U4.15 à U4.26. Les autres objets satisfont déjà 0,50 mm. Aucun changement de routage. Zéro non-connecté et zéro erreur de parité aux seuils étudiés. L’[ERC du schéma commun](../19-monocarte/erc.rpt) garde dix erreurs. Le [minimum JLCPCB au bord fraisé](https://jlcpcb.com/capabilities/pcb-capabilities) est de 0,20 mm avec tolérance de contour standard ±0,20. Ne pas extrapoler à la découpe en V.

Le calcul place le PCB entier, module compris. Le jeu du bas vaut 1,50 moins l’extension. Le haut vaut 0,45. Un décalage positif en Z augmente le premier et réduit le second. Après retrait des incertitudes sur chaque côté, le meilleur décalage égalise les deux jeux. Tolérances cumulées au pire cas, sans distribution statistique.

- Profil atelier hypothétique, fraisage 0,20, dimension module 0,20, position module 0,10, paroi 0,10 par côté et centrage carte 0,10 mm.
- Profil cible hypothétique, mêmes fraisage et dimension module, puis 0,05 pour chacun des trois autres postes. La position du module doit inclure son erreur de référence par rapport aux terminaisons. Ces capacités restent à vérifier.
- Bas pénalisé par fraisage, paroi et centrage. Haut pénalisé par longueur du module, position module, paroi et centrage. Hypothèse de référence de positionnement indépendante du bord fraisé. Si les fixations référencent ce bord, recalculer la chaîne de cotes.

|Extension|Cuivre au bord|DRC P1E / sensibilité|Jeu équilibré nominal|Pire jeu atelier|Pire jeu cible|
|---:|---:|---:|---:|---:|---:|
|1,15|0,20|12 / 0|0,400|−0,050|0,075|
|1,20|0,25|12 / 0|0,375|−0,075|0,050|
|1,25|0,30|12 / 0|0,350|−0,100|0,025|
|1,45|0,50|0 / 0|0,250|−0,200|−0,075|

**Essai conseillé sans changer la règle.** Sur gabarit, reprendre la carte par deux appuis isolants hors antenne. Mesurer la hauteur assemblée entre le bas du décrochement et le point haut du module. Dans une cavité mesurée de 27,00 mm, une hauteur ≤26,70 donne au moins 0,10 par côté si l’erreur totale de mesure et de centrage reste ≤0,05, hors dilatation et vibrations. Nominal à 1,45 de décrochement, hauteur 26,50 et translation +0,20. Reprendre alors l’alignement USB, nappe, objectif, touches et LED. Ce tri ne démontre ni le rendement industriel ni la fixation. Aucun effort de serrage sur l’antenne. Aucune dérogation autorisée.

## 3. Radio et interface thermique

Le solide cuivre 43 descend à Z = 6,96667, soit 0,03333 sous le bord théorique à 7. Le début de la zone interdite de l’empreinte est à 7,05. Ce faible recouvrement en projection peut inclure le départ de l’alimentation RF. Il ne prouve aucun contact électrique. La tolérance de fraisage et la position du module s’y ajoutent. La plaque en aluminium couvre toute l’étendue X de ce cuivre. La distance minimale au plan fini de la plaque se situe entre 4,015 et 4,045 mm, en encadrant Y au point le plus bas du cuivre. Les tolérances et le retour plié restent à évaluer.

Le [guide Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html) recommande de dégager l’antenne hors carte et de viser au moins 15 mm dans le produit. **Écart RF ouvert.** Tester avec et sans plaque, boîtier fermé sur tête factice des deux côtés, aux débits image retenus. Relever pertes, reprises, débit utile, consommation et portée Wi-Fi et BLE. La proximité de la peau, de SW2/SW3 et du blindage interdit de déduire une portée de la seule géométrie.

Les [27 combinaisons](contact.csv) croisent hauteur 2,95 / 3,10 / 3,25, brasure supposée 0 / 0,05 / 0,10 et erreur de position Y de −0,10 à +0,10. Le jeu varie de 0,85 à 1,45. L’interface de 1,10 peut imposer 0,25 de compression ou laisser 0,35 d’air. Relever le jeu réel avant choix d’une interface diélectrique compressible. Valider effort, fluage, tenue vibratoire et isolement. Ne pas combler le jeu uniquement à la pâte.

**48 cas LTspice 26.2.1.** Les douze régimes constants [H06](../06-aluminium/README.md) sont repris à 35 °C pendant 7 200 s. Le modèle thermique concentré fait varier uniquement R71. Le contact ajusté suppose 1,20 mm équivalents à 3 W/(m·K) et 2 K/W de contact. L’air statique est supposé à 0,026 W/(m·K). La plaque absente sert de contrôle négatif. Les six régimes sans plaque sont répétés quatre fois chacun. La commande de coupure thermique est exclue pour montrer le risque.

|A au porté, palier global 614 mW|R liaison K/W|Blindage °C|Coque côté peau °C|Cellule °C|
|---|---:|---:|---:|---:|
|Référence H06|3,53|52,17|42,75|44,18|
|Contact ajusté|3,69|52,18|42,75|44,18|
|Air 0,10 mm|19,78|53,34|42,90|44,33|
|Air 0,35 mm|60,35|55,00|43,11|44,53|

Le côté peau dépasse la cible de travail H06 de 37,35 °C dans tous les cas portés de ce banc. Valeurs simulées de coque, pas de mesure cutanée. Le modèle ne qualifie ni la sécurité du port ni deux heures d’usage. A et B partagent la même puissance imposée au porté. Aucune conclusion de rendement relatif. Relever le profil de charge réel, vérifier le seuil matériel et réessayer les contacts après vieillissement.

## Reproduction

1. Télécharger le STEP lié ci-dessus. Lancer `python3 extraire.py chemin.step` avec Gmsh 5.0.0. Le script contrôle le SHA-256. PDF v1.8 consulté, SHA-256 `27d71971da07c280c6068d08c74720d1a25b8f20cf8494dc1765bdd28d40d435`.
2. Depuis H20, exécuter `python3 bord.py` avec KiCad 9.0.8 puis `bash verifier.sh répertoire_des_deux_dossiers_CAO` avec Blender 5.0.1. Les originaux sont vérifiés avant et après lecture.
3. Exécuter `python3 thermique.py`, lancer LTspice en mode batch sur `contactH20.cir`, puis `python3 thermique.py lire` et `python3 controle.py`. Le journal joint ne conserve pas les chemins locaux.
