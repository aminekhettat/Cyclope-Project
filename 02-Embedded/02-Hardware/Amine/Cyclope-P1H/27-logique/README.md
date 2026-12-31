# H27 · U83, fronts de touche et dégagements de cuivre

**Décision pour la comparaison monocarte.** Remplacer à l’essai les deux tampons de U83 par quatre NAND de Schmitt SN74HCS00QBQARQ1. La variante supprime les six écarts géométriques à 0,20 mm et une pose. Elle garde le défaut de masquage initial du TPS3424 et augmente le nombre de codes du produit. Le faible stock et la sensibilité de KILL aux fuites empêchent de figer ce choix.

[Schéma](Verrou.pdf) · [Nomenclature du verrou](nomenclature.csv) · [Essais](bilan.txt) · [AMDEC](AMDEC.csv) · [Comparaison H23](../23-kill/README.md)

## 1. Correction de la revue H12

La mention de Schmitt dans le descriptif du [74LVC2G126DC-Q100](https://assets.nexperia.com/documents/data-sheet/74LVC2G126_Q100.pdf) ne suffit pas pour autoriser la rampe de la touche. Le tableau des conditions recommandées limite la transition à 10 ns/V de 2,7 à 5,5 V. De plus, les seuils VIH et VIL ne couvrent pas explicitement 3,6 à 4,5 V. [Quarante simulations](touche.csv) avec R83, R84 et C81 donnent entre 5,97 et 30,02 ms/V de 30 à 70 % de SYS sur TOUCHE au relâchement. Cette lenteur constitue un écart électrique même si la sortie de U83 est désactivée. Le SN74LVC2G126 de TI présente aussi une limite de transition. Ne pas substituer cette référence pour corriger le problème.

Le [dessin Nexperia SOT765-1](https://assets.nexperia.com/documents/package-information/SOT765-1.pdf), figure 2, distingue les dimensions du cuivre, du masque et de la pâte. La bibliothèque VSSOP-8 utilisée en H23 donne 0,35 mm de largeur au pas de 0,50 mm. La copie textuelle accessible du dessin ne permet pas de confirmer toutes les flèches de cote. L’empreinte d’origine est inchangée. Réduire sa largeur seule laisserait le problème de lenteur des fronts.

## 2. Logique proposée

Le [SN74HCS00-Q1](https://www.ti.com/lit/ds/symlink/sn74hcs00-q1.pdf), tableau 5.3, accepte les transitions lentes. C’est la référence [C4469587](https://jlcpcb.com/partdetail/C4469587) avec 15 pièces au relevé, 0,3638 à 0,3851 USD. Le DYY [C5217357](https://jlcpcb.com/partdetail/C5217357) disposait de 88 pièces. Son empreinte diffère et n’est pas validée ici. Le [catalogue](catalogue.csv) distingue les valeurs testées et la [nomenclature](nomenclature.csv) présente les seules pièces de la variante.

|Porte|Équation|Fonction|
|---|---|---|
|1|APPUI = NON TOUCHE|Convertir le contact actif bas en demande active haute|
|2|PB = NON (APPUI ET ARM)|Inhiber le bouton avant relâchement qualifié|
|3|INH = NON (DEM ET MEM)|Refuser un départ sans autorisation mémorisée|
|4|PILOTE = NON INH|Commander EN et le rappel KILL|

R86 disparaît car PB est activement maintenu haut au repos lorsque la logique est alimentée. Les entrées libres des portes 1 et 4 sont reliées à SYS. La sortie ne passe plus en haute impédance. Une panne de U83 ou une tension SYS inférieure à 2 V exige donc une revue spécifique. U81, U82 et U84 restent en place. L’interruption vers le logiciel et les fonctions des touches sont inchangées.

À 4,5 V, VIH nécessaire pour U83 vaut au plus 2,66 V sur front montant et VT− minimal 1,21 V. En supposant DEM à 0,7 SYS, marge haute estimée de 490 mV. Pour le [SN74HCS74](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) U82, VT+ maximal de 3,15 V au même point, soit aucune marge avec cette hypothèse. Les limites de sortie du [TPS3424](https://www.ti.com/lit/ds/symlink/tps3424.pdf) sont données à des points particuliers. Aucun encadrement continu de DEM sur tout SYS n’est déduit par interpolation. Lever ce point avant adoption.

## 3. Dimensionnement et vérifications LTspice

584 essais, modèles comportementaux sans macromodèle fabricant, dont répétitions entre bancs. Les grilles utilisent des hypothèses corrélées. Les résultats ne constituent pas une qualification.

* [Rampes initiales](rampe.csv) et [ajustement](choix.csv), 256 cas. Sous 2 V, la sortie est supposée suivre SYS en défaut. Rampe de 100 µs à 100 ms, fuite EN de ±1 µA et 100 pF. Avec 390/390 kΩ, douze essais franchissent le seuil montant minimal de 1,07 V. Le couple 220/180 kΩ manque quatre fois 1,2 V lors de la courte commande imposée. Avec R89 de 160 kΩ et R85 de 137 kΩ, 32 profils sans franchissement de 1,07 V pendant les rampes parasites, maximum 1,0083 V. Minimum en commande de 1,2325 V, marge de 32,5 mV. Le niveau parasite dépasse 0,4 V, limite logique basse du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf). Le non-franchissement du seuil montant ne démontre ni l’arrêt d’un convertisseur déjà actif ni son comportement sous UVLO.
* [Fuites](fuite.csv) et [sensibilité à une fuite supplémentaire](humidite.csv), 72 cas. La sortie HCS est spécifiée à SYS − 0,1 V pour 20 µA. R11 de 1 MΩ conduit à une charge continue majorée de 21,64 µA à 4,8 V, contre 19,82 µA avec 1,6 MΩ et 19,00 µA avec 2,2 MΩ. Le calcul porte sur un PG bas et un pont à −1 %, hors transitoires. À 3,16 V, 2,2 MΩ échoue à 425 nA. Pour 1,6 MΩ, la marge haute KILL est de 484 mV à 225 nA et 161 mV à 425 nA. Elle s’annule vers 525 nA. Exiger une carte propre et une mesure sous humidité et température. Le banc ne modélise pas physiquement la condensation.
* [Premier essai logique](nand.csv), [comparaison avec 2,2 MΩ](retenu.csv) et [variante KiCad à 1,6 MΩ](marge.csv), 216 cas. Les scènes suivent H23. Sur les six profils du dernier banc, aucun départ avant commande. En scène 9, aucun départ avec touche initialement bloquée. Les scènes 4 et 5 interrompent les douze marches sur perte de PG à 1,65 s. En scène 2, les six défauts précoces sont ignorés. Deux des six en scène 3 le sont aussi. Le comportement sous tension valide est modélisé avec des portes idéales, sans propagation ni défaut de mémoire. Les rampes parasites sont traitées séparément. Le firmware vierge, le PMIC réel et la caméra ne sont pas simulés dans cette série.

## 4. Géométrie, fabrication et bilan de pièces

Les deux circuits U82 et U83 emploient le même dessin TI BQA0014A 4224636/A. Les 14 plages périphériques mesurent 0,60 × 0,25 mm, le pad thermique relié à GND mesure 1 × 1,5 mm. Les [105 comparaisons](bqa.csv) donnent 0,25 mm au minimum entre rectangles de cuivre. Pour une ouverture de masque élargie de 50 µm par côté, le pont calculé est de 0,15 mm minimum. Cette hypothèse est à vérifier dans les Gerber. Vérifier la couleur, le cuivre et le procédé selon les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-assembly-capabilities) et les [espacements d’assemblage](https://jlcpcb.com/help/article/minimum-spacing-for-smd-components). Prévoir contrôle des soudures cachées. Le modèle VRML repris de H12 représente le volume limite seulement.

[ERC](erc.rpt) sans anomalie, 74 broches contrôlées dans le XML, [DRC et parité](drc.rpt) sans écart géométrique ou de parité à 0,15 mm. Le [DRC à 0,20 mm](drc-020.rpt) passe de six écarts géométriques à zéro. Les 47 liaisons manquantes donnent toujours le code 5. Projection temporaire sans routage sur 42 × 19 mm, quatre couches, treize passifs 0402 et 0603. Aucun changement de règle sur le projet d’origine.

|Critère|H23|H27|
|---|---:|---:|
|Codes et poses du verrou|14 / 18|14 / 17|
|Pièces du verrou, USD|2,0121–3,0336|2,0789–3,1049|
|Rectangle indicatif, mm²|141,03|128,86|
|Ac complet, codes et poses selon H19|46 / 116|48 / 115|
|B complet, codes et poses selon H19|50 / 116|51 / 115|

La réduction du rectangle dépend du placement. Les valeurs 137 kΩ, 160 kΩ et 1,6 MΩ limitent la mutualisation des codes. Le bilan ne cumule pas les variantes H24 à H26 rejetées. Les essais physiques, l’assemblage complet et l’AMDEC restent ouverts.

## 5. Reproduction

Lancer python3 generer.py, exécuter LTspice 26.2.1 -b sur les huit fichiers .cir, puis normaliser chemins et fins de lignes des .log. Lancer python3 kicad.py avec KiCad 9.0.8, python3 controle_bqa.py et python3 controle.py > bilan.txt. Les CSV des bancs sont en unités SI sauf indication. Les colonnes de synthèse par scène donnent le nombre de EN actifs avant le geste, à 860 ms, 1,55 s et 1,9 s, avant puis après un nouvel appui.
