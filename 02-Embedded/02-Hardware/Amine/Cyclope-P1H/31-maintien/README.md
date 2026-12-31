# H31 · Séparer la temporisation caméra de l’autorisation de marche

**Décision.** La variante E est la meilleure des cinq sur le maintien à faible tension et le retour de SYS détecté. La conserver comme témoin. Son coût de douze poses supplémentaires et les défauts résiduels empêchent de la retenir pour le produit. Aucune modification du témoin P1E ou du routage produit.

[Schéma E](E/Maintien.pdf) · [Résultats LTspice](bilan.txt) · [Budget](budget.csv) · [AMDEC](AMDEC.csv) · [Décharge H30](../30-arret/README.md) · [Retours H29](../29-isolation/README.md)

## 1. Fonction recherchée

Le verrou H27 produit PILOTE, qui attaque le diviseur R89/R85 de 160/137 kΩ. En H30, le maintien par 1 µF directement sur EN laisse un ordre de marche après perte de SYS. Ici C302 est déplacé sur TEMPO, séparé de EN par la quatrième porte du [SN74HCS08](https://www.ti.com/lit/ds/symlink/sn74hcs08.pdf). Les trois premières portes conservent l’inhibition matérielle des trois LDO.

- À la marche, VALID monte depuis V33 via R302 de 10 kΩ. R311 de 39 kΩ charge C302 de 1 µF. R312 de 10 kΩ limite le courant vers 4A en cas de perte de V33. La sortie HOLD peut alors entretenir EN via D311.
- À l’arrêt forcé par la touche, INH coupe immédiatement les autorisations caméra via Q301. TEMPO décroît. Le soutien temporaire de EN doit laisser les LDO décharger leurs sorties tant que SYS et SAFE restent valides.
- Lors d’un arrêt normal, le firmware doit terminer la séquence caméra de H14 avant de tirer MR bas via STOP. Cette commande retire SAFE et supprime le maintien dans C, D et E. En cas de perte de SYS, ce circuit ne fournit aucune réserve d’énergie. Un court-circuit sur V33 reste un défaut distinct.
- La [fiche TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) spécifie EN bas à 0,4 V au plus et haut à 1,2 V au moins. En reprise, 1,07 V est le premier seuil montant possible. Un dépassement indique un risque. La simulation ne démontre ni l’amorçage du convertisseur ni un redémarrage effectif du logiciel.

## 2. Cinq montages à périmètre commun

|Essai|Modification par rapport à A|Résultat critique|
|---|---|---|
|[A](A/Maintien.pdf)|Base, 4B à V33 et HOLD vers EN par BAS116H|22 franchissements de 1,07 V sur 72 retours|
|[B](B/Maintien.pdf)|Q311 commandé par U82.6, complément de ARM, tire 4B bas|12 sur 72, le temps de rétablir l’inhibition|
|[C](C/Maintien.pdf)|Q311 commandé par SAFE en amont de la BAS116H et R313 de 100 kΩ à la masse|0 sur 72 pertes détectées, maintien insuffisant à faible SYS dans six cas sur 108|
|[D](D/Maintien.pdf)|Diode avant Q311, source de Q311 sur EN, filtrage 4,7 nF|Couplage grille-source et 18 franchissements sur 216 reprises avec filtre|
|[E](E/Maintien.pdf)|C avec diode Schottky RB751S40T1G|0 sur 216 pertes détectées, défaut de décharge de TEMPO encore dangereux|

Ces nombres décrivent des balayages déterministes. Les scénarios ne sont pas équiprobables. La projection KiCad D inclut le filtre. Les expériences sans filtre et à 330 pF sont des sensibilités électriques du même circuit.

### Délais et conditions initiales

[96 essais](delai.csv) avec V33 déjà établi, 0,6 à 1,2 µF, seuils Schmitt hypothétiques 50/20 % ou 70/40 %, fuite d’entrée ±1 µA. Après 5, 20, 50 puis 100 ms de marche, respectivement 0, 4, 12 et 16 des 16 cas maintiennent EN au moins 10 ms. À 100 ms, la durée simulée va de 19,51 à 70,43 ms. VALID peut descendre à 2,477 V au début de la charge. Ne pas initialiser la caméra avant qualification du délai et des seuils. Ces 100 ms restent une piste de test firmware. La tolérance de la capacité effective et la tenue des seuils sur température restent à démontrer.

### Retour avant stabilisation

[Essais A et B](coupure.csv), [C](serie.csv) et [E](retour.csv). SYS passe à zéro en 1 µs et revient après 0,1 à 200 ms, en 5 µs ou 1 ms. V33 chute en 20 µs, 2 ms ou 40 ms, indépendamment de SYS. Avant la coupure, TEMPO est chargé. La tension de retour est comptée à partir du passage de SYS à 2,4 V. L’état en dessous de cette valeur n’est pas qualifié.

C avec rappel 100 kΩ atteint 0,243 V au maximum lors d’une perte reconnue. Pour une perte supposée ignorée, 22 cas sur 72 dépassent 1,07 V avec le rappel de 1 MΩ du contre-essai. E avec 100 kΩ reste sous 0,300 V lors des 216 pertes reconnues. Le délai et la réponse du [MAX811T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) sont imposés. Aucun modèle réel de rejet des microcoupures. La distinction entre coupure reconnue et ignorée est indispensable.

**Point bloquant commun.** Le modèle de protection de 4A voit jusqu’à 298 µA depuis le condensateur et une excursion de 0,315 V au-dessus de V33. R312 réduit le courant, sans garantir que la tension reste dans les conditions recommandées de U301. Les valeurs sous 2 V d’alimentation du SN74HCS08 sont exploratoires. Les profils de V33 sont imposés et ne tiennent pas compte de l’énergie ainsi réinjectée.

### Marge à faible batterie et réveil tardif

- [C](marge.csv) à SYS de 3,16 V, SAFE de 80 à 97 % de SYS et chute directe de 0,9 V, minimum EN de 0,873 V. La [BAS116H](https://assets.nexperia.com/documents/data-sheet/BAS116H.pdf) est étudiée pour sa faible fuite. La tension de grille disponible limite la tension en amont de D311.
- [D](inverse.csv) donne au moins 1,775 V pendant le maintien. Au [relâchement de SAFE](front.csv), les 500 pF supposés entre grille et source peuvent porter EN à 3,85 V avec seulement 100 pF sur EN. Avec 4,8 nF au total, le pic tombe à 0,567 V, au-dessus du bas garanti. Lors de la [reprise après 100 µs](residu.csv), le filtre peut laisser EN à 2,07 V.
- [E](schottky.csv) avec la [RB751S40T1G onsemi](https://www.onsemi.com/download/data-sheet/pdf/rb751s40t1-d.pdf), cathode en 1. À 25 °C, la fiche donne 0,37 V maximum à 1 mA, 500 nA maximum à 30 V en inverse et 2,5 pF maximum à 1 V et 1 MHz. Ces points ne qualifient pas la plage thermique ni le faible courant du montage. En imposant 0,37 V, EN reste au-dessus de 1,403 V. Même avec 0,5 V, le minimum simulé est 1,274 V. La tension grille-source ne garantit pas la résistance de conduction du MOS réel.
- [108 essais de fuite](fuite.csv). Démarrage avec V33 absent. Pour 500 nA de fuite inverse imposée, EN atteint au moins 1,286 V. À 2 µA, ce minimum tombe à 1,175 V. Vérifier la dispersion à chaud, l’humidité et le courant absorbé lorsque U301 est hors tension.
- Retour de SYS puis libération de SAFE après 140 ou 560 ms, [C](usb.csv) et [E](reveil.csv). Le cas à 100 ms dans C est un stress supplémentaire. Pour E avec R311 intact et entrée sans fuite imposée, maximum 0,125 V. Si R311 s’ouvre après charge et que les lignes caméra maintiennent V33 à 2,5 V, EN atteint 2,492 V. Cette combinaison exige un traitement des retours de H29. La recharge est représentée par le retour de SYS. Les bancs ne reproduisent pas les circuits USB-C, le chargeur ni sa terminaison.

## 3. Budget et validation physique

[Catalogue](catalogue.csv) et [BOM du sous-ensemble E](E/nomenclature.csv). Par rapport aux 110 pièces et 50 codes de Ac mixte H28, E passe à 122 pièces et 52 codes. Supplément de 59,34 mm² en somme de rectangles et de 0,30 à 0,68 USD hors pose. La variante A atteint déjà 119 pièces. Le décompte ne recompte pas les cinq rappels et éléments de diviseur existants. La seconde base B de budget.csv correspond à BQ25628 et MAX17048. Les références câblées sont des essais locaux.

La Schottky [C232576](https://jlcpcb.com/partdetail/C232576) disposait de 76 979 unités au relevé contre 11 568 pour [C477990](https://jlcpcb.com/partdetail/C477990), à requalifier. Le boîtier SOD-523 économise environ 6,8 mm² de rectangle par rapport à la BAS116H en SOD-123F. La diode ne suit pas le format impérial des résistances et condensateurs. Aucun nouvel achat externe. La branche de maintien n’a pas de source active après extinction de V33 et de HOLD dans le modèle idéal. Le courant de repos réel, notamment les fuites sur SAFE et le MOS, reste à mesurer.

KiCad 9, quatre couches, passifs 0402 et 0603, ERC sans message sur les cinq essais. Zéro violation géométrique ou écart de parité aux deux seuils 0,15 et 0,20 mm. Il reste 26 liaisons physiques à réaliser dans A et 30 dans chacun des autres essais. [ERC E](E/erc.rpt), [DRC E](E/drc.rpt), [contrôle à 0,20 mm](E/drc-020.rpt). J0 représente les nœuds externes à chaque sous-ensemble. Aucun routage, aucune qualification du modèle mécanique complet ou de l’assemblage.

## 4. Reproduction et limites

Depuis H31, exécuter python3 variante.py, puis LTspice 26.2.1 en mode -b sur les douze fichiers .cir. Rapatrier les .log en normalisant les chemins et exécuter python3 controle.py pour recréer les CSV et la synthèse. Le cas SYS 3,7 V, SAFE 90 %, chute 0,6 V, coin 2 de inverseH31 a convergé par Gmin après échec de Newton direct. Exécuter python3 kicad.py puis python3 budget.py avec pcbnew.

1 620 exécutions comportementales. Les modèles TI de régulateurs restent dans H30. Les modèles utilisés ici comprennent un MOS niveau 1 avec diode de corps explicite, des capacités fixes, des seuils et des chutes de diode imposés. Aucune validation sur silicium. Le banc de délai, les simulations de reprise et les essais de marge isolent des fonctions distinctes. Ils ne constituent pas une simulation en boucle fermée du produit.

**Piste suivante.** Chercher une coupure indépendante de la charge stockée dans TEMPO. Tester l’effacement sur défaut précoce et la disparition du retour caméra avant toute intégration. Mesurer simultanément SYS, SAFE, PILOTE, EN, V33, VALID, TEMPO et les trois sorties caméra. Toute remise en marche doit nécessiter le relâchement puis un nouvel appui.
