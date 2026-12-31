# H18 · SYS, verrou H12 et pointes radio

**Décision en étude.** Conserver provisoirement le MAX811T du verrou et sa liaison directe à SYS. Refuser un filtre série sur son alimentation. Abaisser le seuil sans caractériser le pack et la carte retarde aussi la mise en sécurité. Une alerte sur SYS seule ne garantit pas la séquence caméra pour les défauts rapides.

[Rejeu H07](radioH18.csv) · [Seuils](seuilH18.csv) · [Pertes](perteH18.csv) · [Limites calculées](budget.svg) · [Allocations](allocation.csv) · [AMDEC](AMDEC.csv)

## 1. Risque d’arrêt lors d’une émission

Le [cas H07](../07-conversion/extremesH07.csv) impose un échelon de stress de 65 à 858 mA sur la sortie 3,3 V. Ce pic de 100 µs n’est pas encore mesuré sur le produit. À 3,32 V en amont et 520 mΩ de chemin, le modèle à découpage descend à 2,687 V sur SYS pendant que l’ESP reste au-dessus de 3,094 V et PG au-dessus de 3,147 V. Le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) surveille la sortie via FB, avec seuil descendant typique de 90 % et délai typique de 14 µs. PG ne peut pas annoncer à temps ce défaut d’entrée.

H18 rejoue les minima et maxima par µs du convertisseur H07. Sur les deux chemins résistifs H07 à 3,32 V, la durée continue sous 3 V est comprise entre 101,9 et 106,0 µs selon l’enveloppe. Chaque rejeu relie les points par interpolation linéaire et ne conserve pas les fronts de commutation individuels. L’empreinte de ces fronts doit être contrôlée au point de mesure de U81.

|U81, variantes étudiées|Seuil sur température|Durée sous le seuil haut pour le premier rejeu|Conséquence|
|---|---|---|---|
|MAX811TEUS+T C7272|3,00–3,15 V|114 µs|Risque de remise à zéro même si V33 tient|
|MAX811SEUS+T C33724|2,85–3,00 V|106 µs|Le conflit subsiste|
|MAX811REUS+T C53437|2,55–2,70 V|16,4 µs|Marge de coupure et niveau logique à vérifier, pas de garantie d’immunité|

La [fiche MAX811](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) donne un délai typique de 20 µs pour un dépassement de 125 mV. La colonne qualif20 est un indicateur de durée. Elle ne modélise ni l’immunité réelle aux transitoires ni un délai garanti. Une remise à zéro reconnue peut effacer ARM et MEM puis entraîner un arrêt persistant. Le maintien de RESET à la remontée dure de 140 à 560 ms selon la fiche. Ne pas confondre ces deux durées.

## 2. Détection directe et filtre écarté

Le [banc de touche](toucheH18.csv) inclut la sortie SAFE haute, une résistance de sortie hypothétique de 100 Ω, R83/C81 de qualification et la touche fermée. À SYS = 3,16 V et 470 Ω en série sur VCC du superviseur, la tension de U81 tombe à 3,119 V. Une touche peut alors provoquer elle-même l’arrêt. À 10 kΩ, la tension calculée descend à 2,454 V dans l’hypothèse où SAFE reste haute. Le banc décrit l’apparition du défaut, sans prédire les oscillations qui pourraient suivre. Même cette résistance ne garantit pas le maintien au-dessus de 3,15 V pendant le pire rejeu. Le condensateur peut en outre maintenir le superviseur au-dessus de SYS pendant la coupure.

Pour une rampe descendante partant de 3,32 V, liaison directe représentée par 0,1 Ω et 100 nF, seuil de 3,00 V puis réponse de 20 µs, l’avance calculée sur le passage à 2,70 V est de −19,83 µs pour une perte en 2 µs, −1,94 µs en 200 µs et +160,71 µs en 2 ms. Les limites 2,70 et 2,00 V sont des repères d’étude pour la logique. Ces délais ne sont pas ceux de la chute de V33. H17 reste nécessaire pour son analyse.

Le [74LVC2G126-Q100](https://assets.nexperia.com/documents/data-sheet/74LVC2G126_Q100.pdf) donne VOH minimal de VCC − 0,1 V à −100 µA dans les conditions de la fiche. Le pont EN 56/47 kΩ reste sous 50 µA en continu jusqu’à 4,8 V hors fuites. Au coin étudié, avec 1 µA de fuite, la commande drive=2 applique VCC − 0,1 V puis 75 Ω de sortie. Le minimum EN est 1,142 V, seulement 12 mV au-dessus du seuil montant maximal de 1,13 V, mais 112 mV au-dessus du seuil descendant maximal de 1,03 V. Le cas hypothétique à 80 % donne 0,945 V. Cette comparaison suppose que DEM et MEM restent valides, sans simuler une réactivation.

## 3. Allocation de la résistance et de la charge

Pour un convertisseur de rendement η à puissance constante, la limite de résistance série à la tension SYS choisie est R = (Vsource − SYS) × SYS × η / (3,3 × I33). Les [280 cas](budgetH18.csv) vérifient le modèle réduit par la racine haute du bilan de puissance. L’accord numérique est un contrôle des équations. Il ne valide ni le rendement ni le pack.

À Vsource = 3,32 V, η = 84 % supposé et I33 = 858 mA, la cible de travail 3,20 V laisse 50 mV au-dessus du seuil haut de U81. Il faut au plus 114 mΩ au total. À 520 mΩ, le plafond calculé devient 188 mA. À 190 mΩ, il atteint 514 mA. Ces valeurs n’incluent ni les autres consommateurs de SYS ni un courant de charge simultané.

L’[allocation](allocation.csv) reprend 120 ou 400 mΩ pour la cellule et 70 mΩ communs pour protection, faisceau, connecteur et conducteurs. L’AXP2101 annonce jusqu’à une résistance aussi basse que 50 mΩ, valeur indicative. Le [BQ25628](https://www.ti.com/lit/ds/symlink/bq25628.pdf) indique 15 mΩ typiques et 25 mΩ au maximum dans les conditions de la fiche. Avec cellule à 120 mΩ, chemin BQ à 215 mΩ et 858 mA, il faudrait déjà 3,4265 V en amont. Pour 350 mA, il faudrait 3,2924 V. Ces estimations ne sont pas des seuils de protection du pack.

**Exigences de validation.** Mesurer simultanément cellule, connecteur, SYS à U81 et au buck-boost, SAFE, EN, PG et V33 au module. Déduire la résistance équivalente à 10 µs, 100 µs et 1 ms par ΔV/ΔI au froid, à chaud et en fin de décharge. Vérifier la dispersion de la protection du pack et les contacts sous vibration. Côté firmware, comparer acquisition et transfert simultanés puis décalés, Wi-Fi et BLE à image identique. Valider le débit, l’annonce batterie faible et les deux heures en charge utile. Le mode réduit ne doit pas engendrer de réveil autonome.

## 4. Recoupement à découpage et KiCad

Le [cas TI à 100 mΩ](cibleH18.log) reprend le cas H07 n°0, seule la résistance série change. Source 3,32 V, L = 376 nH, C entrée 10 µF, C sortie 12 µF, distribution 80 mΩ puis 4 µF au module. [Extraction par phase](cible.csv). Pendant la pointe, minimum SYS 3,2091 V et ESP 3,1351 V. Crête dans l’inductance 1,626 A. Le modèle réduit à 84 % donnait 3,2152 V sur SYS. La marge de 9,1 mV sur 3,20 V ne justifie pas une spécification de série. Les 114 mΩ restent une limite de calcul statique. La température, les inductances de câblage, les appels d’autres charges, le PMIC et les dispersions peuvent consommer la marge.

[Contrôles KiCad 9.0.8](variants.csv) du verrou de 17 pièces sur copies indépendantes H12. Aucun changement de routage. T, S et R ont même brochage et empreinte SOT-143. Les [prix et codes](catalogue.csv) sont ceux de la consultation JLCPCB. Le T est le moins cher des trois. Les trois contrôles ERC sont vierges et la parité est correcte. Au jeu de 0,15 mm les projections donnent zéro violation géométrique et 43 liaisons manquantes, donc aucune carte libérable. Au jeu exploratoire de 0,20 mm, six erreurs sur les pastilles de U83 espacées de 0,15 mm. La valeur de [JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/) pour pastilles CMS de réseaux différents est 0,15 mm. Marge géométrique nulle sur ce point. Le filtre série écarté à la simulation n’est pas implanté.

|Grade|ERC|DRC 0,15|DRC 0,20|
|---|---|---|---|
|T|[ERC](T-erc.rpt)|[DRC](T-drc.rpt)|[DRC renforcé](T-drc-020.rpt)|
|S|[ERC](S-erc.rpt)|[DRC](S-drc.rpt)|[DRC renforcé](S-drc-020.rpt)|
|R|[ERC](R-erc.rpt)|[DRC](R-drc.rpt)|[DRC renforcé](R-drc-020.rpt)|

## 5. Reproduction

785 cas LTspice 26.2.1. Rejouer generer.py avec Python 3 depuis H18 pour produire onde18.inc depuis les enveloppes H07. Copier les six .cir, cet include et TPS63802_TRANS.LIB de Cyclope-P1F/Complement dans le dossier de calcul. Utiliser le modèle adapté H07, empreinte SHA-256 451d9f1371068a6100666a1a80d32989ecd7073823b96e9a96cc998e4f9eb7df. Conserver la réserve sur la modification XNOR et l’avertissement de coefficient d’émission de diode. Le cas cible est le seul nouveau calcul à découpage. Les autres bancs utilisent des enveloppes et des lois comportementales. Aucun macromodèle MAX811 qualifié dans cette étude.

Exécuter LTspice en mode -b sur les six bancs. Rapatrier les logs en normalisant les chemins et fins de ligne. Lancer python3 -B controle.py pour les 784 cas paramétriques, python3 allocation.py puis python3 cible.py chemin/cibleH18.raw avec NumPy. Unités SI sauf indication explicite. Lancer python3 kicad.py avec pcbnew 9.0.8 pour générer les trois projections temporaires et conserver les rapports. Aucun essai physique ni changement de carte de référence.
