# H12 · Verrou compact pour les deux variantes

**Résultat de l’étude.** Conserver la variante 17 pièces pour la comparaison mécanique. La version 16 pièces perd la marge recherchée sur les rampes d’alimentation. La solution 17 pièces passe les scénarios fonctionnels modélisés, mais la preuve d’absence de réveil par USB reste ouverte. Les conditions électriques à très basse tension et l’interaction avec les deux PMIC sont encore à vérifier.

[Schéma](Verrou.pdf) · [Liste des composants](nomenclature.csv) · [Sous-total B](cumul.csv) · [Mesures simulées](bilan.txt) · [Risques](AMDEC.csv)

|Périmètre identique|H08|H12|
|---|---:|---:|
|Verrou seul, codes / pièces|13 / 20|13 / 17|
|Rectangle de placement indicatif, mm²|193,60|141,03|
|Prix pièces du verrou en USD|2,0606 à 3,2669|2,0116 à 3,0326|
|Charge H11 et conversion H07 option 1 comprises, codes / pièces|26 / 49|27 / 46|
|Même sous-total, USD|5,3172 à 8,0283|5,2682 à 7,7940|

Le gain géométrique de 27,2 % concerne le rectangle du bloc. L’orientation, les voies de passage et les dégagements de la carte complète peuvent le modifier. Le verrou utilise toujours 13 codes, avec une référence partagée de moins dans le cumul. Les prix proviennent des catalogues H02, H05, H07, H08 et [H12](catalogue.csv), hors montage. Les sous-totaux n’incluent ni touche, ni jauge, ni protections USB et thermique, ni surveillance de vie du logiciel, ni ESP ou caméra. Ne pas les comparer aux 84 pièces de la P1E entière.

## Fonction et arbitrages

* U81 [MAX811TEUS+T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) remplace TPS3808G33, la sélection de délai R81, le rappel de sortie R82 et le rappel externe R88. RESET est actif bas à sortie push-pull. Le seuil sur température s’étend de 3,00 à 3,15 V contre 3,024 à 3,116 V en H08. Le délai fixe va de 140 à 560 ms. MR comporte un rappel de 10 à 30 kΩ. À 4,8 V, prévoir jusqu’à 480 µA pour le forçage bas hors fuites. Exiger une impulsion d’au moins 10 µs. Le circuit consomme typiquement 2,7 µA et au plus 10 µA au point spécifié de 3,6 V. Les 21 453 unités relevées pour C7272 motivent la comparaison avec TPS3831G33 à quatre unités, TPS3831K33 au seuil plus bas et TPS3840PL30 nécessitant une capacité de délai. Requalifier le seuil face à la caméra et au pack.
* U82 garde les deux mémoires [SN74HCS74](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf). La version BQA C2919014, 28 682 unités relevées, réduit le rectangle du composant de 44,29 à 13,63 mm². L’empreinte reprend le dessin TI 4224636/A avec plage centrale à GND, ouverture de pâte 0,95 × 1,38 mm et sans vias dans cette plage. Le modèle VRML représente seulement le volume extérieur maximal. Vérifier la soudure du pad central.
* U83 [74LVC2G126DC-Q100H](https://assets.nexperia.com/documents/data-sheet/74LVC2G126_Q100.pdf) C548590, 2 989 unités relevées, remplace Q81 et la porte AND. La première voie ne transmet la touche qu’après armement. La seconde ne transmet DEM que si MEM est mémorisé. Les deux sorties déconnectées sont polarisées par R86 vers SYS et R85 vers la masse respectivement. Les entrées Schmitt tolèrent les transitions lentes. R84 limite la décharge de C81. R89 atténue une sortie parasite éventuelle de U83. Les consommations à niveaux intermédiaires et les courants de fuite doivent être mesurés. Les limites de fuite en haute impédance indiquées à 3,6 V ne garantissent pas la plage complète de SYS.
* Le [TPS3424A11C13A](https://www.ti.com/lit/ds/symlink/tps3424.pdf) conserve C82, C83 et la ligne INT_N rappelée au 3,3 V commuté. C84 à C87 découplent les quatre circuits. SAFE efface les deux mémoires pendant une demande d’arrêt. Une fois la touche relâchée et le filtre chargé, ARM permet un appui. Le front de DEM échantillonne ARM dans MEM et maintient KILL. Un appui long force DEM bas indépendamment du logiciel. Un bouton se coinçant après armement peut imiter un premier appui. La mémoire n’interdit pas ce premier départ.

## 532 cas sous LTspice 26.2.1

|Essai|Constat|
|---|---|
|logiqueH12, 36|Reprise des 12 histoires de H08 à trois jeux de délais, avec décharge de sortie simplifiée. 21/36 pour DEM seul, 24/36 pour DEM avec validité, 36/36 pour la mémoire. Les 108 traces sont dans transitions.csv.|
|ensembleH12, 48|Premier montage 47 kΩ et jusqu’à 1 µF effectif. Quatre départs manqués sur appui à 650 ms lorsque la sortie du superviseur atteint seulement 80 % de SYS et le délai vaut 560 ms. Les transitions de bascule nulles ont été ajustées par le simulateur à 1 ns dans ce premier essai.|
|filtreH12, 96 et partageH12, 144|Le critère exige une charge dépassant 75 % de SYS, une décharge sous 15 % et un rebond de 5 ms restant sous 35 %. À 30,1 kΩ partagé avec H11, les huit cas à 0,35 µF échouent. À 39 kΩ les 48 points de 0,35 à 0,56 µF passent.|
|corrigeH12, 48|39 kΩ et 470 nF nominaux. Les 48 cas passent avec une fuite de sensibilité allant jusqu’à 2 µA sur REL. La plage effective exigée de C81 reste à prouver.|
|rampesH12, 64|Hypothèse défavorable où la sortie suit SYS sous 2 V. Sans pont, 0/32 satisfont les seuils choisis. Avec 56 kΩ et 47 kΩ, 32/32. Maximum 0,950 V arrondi par excès sur les rampes, minimum 1,353 V arrondi par défaut pendant la commande.|
|retenuH12, 48|Le montage 17 pièces inclut le pont et passe les 48 contrôles de fenêtres et de durée. Maximum EN dans la fenêtre arrêtée 0,187 V par excès.|
|communH12, 48|Réutiliser 47 kΩ pour R83 et R86 économiserait un code. Quatre échecs au délai de 560 ms dans la grille combinée, bien que le filtre seul paraisse acceptable à une échéance plus longue.|

**Ce qui manque.** Le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) spécifie une montée de seuil EN à partir de 1,07 V, une descente à partir de 0,97 V et un niveau logique bas garanti à 0,4 V. Les rampes restent sous les seuils de commutation du modèle avec seulement 20 mV environ de marge sur le plus bas, au-dessus du niveau logique bas garanti. L’essai suppose une commande correcte dès 2 V. Les temporisations des bascules, le comportement analogique de DEM, les impulsions ignorées pendant le masquage, les retours parasites et le seuil du tampon entre 3,6 et 4,5 V restent à qualifier. Le scénario USB utilise une validité imposée. Le modèle ne simule ni la charge réelle ni le comportement usine du PMIC.

Mesurer en priorité le délai de disponibilité de la touche, les deux alimentations du [plan H05](../05-comparaison/README.md), les rampes à chaud et à froid, la disparition puis le retour du câble avec et sans cellule et les coupures avec logiciel figé. Relever SYS, SAFE, REL, PB, ARM, DEM, MEM, KILL, EN, V33 et le courant de veille. L’ergonomie doit prévoir le temps d’armement après un défaut. Le retour utilisateur peut être retardé, sans dépendance au logiciel pour forcer l’arrêt.

## Contrôle KiCad 9.0.8

Feuille autonome d’étude et projection temporaire sur la monocarte 42 × 19 mm, quatre couches. ERC sans erreur, 66 broches connectées vérifiées. MR est représentée comme entrée à rappel interne par une broche passive, avec commande externe à drain ouvert. Vérifier cette interface en intégration. Les 13 passifs sont en 0402 ou 0603. Parité sans erreur. Aucune piste. Les deux DRC conservent 43 liaisons manquantes.

* [DRC au réglage de la P1E](drc.rpt) avec isolement de 0,15 mm, aucune violation géométrique.
* [DRC à 0,20 mm](drc-020.rpt) avec six écarts entre pastilles adjacentes de U83. L’empreinte KiCad VSSOP-8 utilise 0,35 mm de largeur au pas de 0,50 mm. Vérifier le [plan Nexperia SOT765-1](https://assets.nexperia.com/documents/package-information/SOT765-1.pdf), le masque et la pâte avant toute fabrication. Garder les deux rapports. Aucun assouplissement de la carte de référence.

Pour rejouer, générer les variantes avec `python3 generer.py`, exécuter les huit fichiers .cir en batch puis lancer `python3 -B controle.py logiqueH12.raw` avec NumPy. Le filtre, le partage et les rampes sont fournis directement. Lancer ensuite empreinte.py, schema.py, placement.py puis cumul.py avec Python 3 et pcbnew disponibles. Aucun résultat de mesure physique ni de contrôle PCBA complet.
