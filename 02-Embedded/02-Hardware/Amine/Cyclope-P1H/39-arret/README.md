# H39 · AXP2101 et appui long unique

**Décision.** Garder l’AXP2101 C3036461 pour la gestion de l’énergie et réserver à une commande indépendante le droit de démarrer. Conserver T3 comme témoin. Ni l’absence de verrou ni le montage Q391 ne sont qualifiés. Aucun routage autorisé. Le [comparatif H37](../37-comparatif/README.md) reste inchangé.

[Contrat exécutable](gestes.py) · [Scénarios](gestes.csv) · [Sensibilité EN](veille.csv) · [Q391](serie.csv) · [Rappel de SAFE](rappel.csv) · [Schéma d’essai](Verrou.pdf) · [AMDEC](AMDEC.csv)

## Architecture et profil de livraison

Le port USB alimente la charge protégée et limitée indépendamment du logiciel. SYS alimente directement VIN du TPS63802. L’autorisation EN doit rester basse indépendamment de la mise en activité du chargeur. Le 3,3 V commuté alimente l’ESP32-S3. Les commandes des LDO caméra restent inhibées jusqu’à la séquence volontaire. Aucun auto-maintien depuis le 3,3 V. Un profil de lot qui alimente directement la caméra ou réinjecte par les bus est éliminatoire. L’option [RGB](../38-axp/README.md) laisse uniquement le rouge à la charge.

**Option la plus simple à qualifier.** POK seul, avec autorisation matérielle issue d’une indication de marche fiable. Écarter toute dépendance au réglage d’un LDO après démarrage. La [fiche AXP2101 V1.4](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf), §6.5.4, permet par personnalisation le réveil sur VBUS, insertion de batterie, IRQ basse plus de 16 ms ou retour de la batterie au-dessus de 3,3 V en charge. REG20 indique la cause après coup. Une correction par le logiciel arrive trop tard.

Exiger du fournisseur la configuration et une preuve sur lot vierge pour les quatre sources désactivées, PWRON actif, REG27[1:0] = 11 (2 s), REG27[3:2] = 01 (6 s), REG22[1:0] = 10 (arrêt activé sans redémarrage selon la table). Le texte §6.5.4.3 cite les bits [3:2] de REG22 pour la reprise, en contradiction avec la table. Faire confirmer le comportement, y compris si le bouton reste enfoncé, si les paramètres sont perdus et si le pack se reconnecte. REG10[0] permet l’arrêt logiciel. Le mode charge seule, les seuils usine, le profil cellule, le comportement de SYS et le premier démarrage USB restent à qualifier. L’absence de preuve sur le code JLCPCB suffit à bloquer l’option native.

## F7 · Automate demandé au matériel et au firmware

- État initial inhibé. Accepter un appui après 50 ms de relâchement stable sur alimentation saine. Seul un nouvel appui long peut démarrer. Un appui commencé à l’arrêt ne doit pas servir aussi d’ordre logiciel d’arrêt.
- En marche, conserver le menu bref. Dès le préavis T3 inhiber la caméra. Proposition de commande normale à 1,5 s sur la même touche, remplaçant les 800 ms de H32. Le seuil T3 peut arriver à 1,780 s. Le firmware doit donc lancer lui-même la séquence de coupure sans attendre INT. Le modèle suppose la coupure immédiate à 1,5 s. Prévoir et mesurer un délai de sauvegarde et de coupure inférieur à la marge de 1,707 s avant le premier forçage possible.
- Si l’appui persiste et le logiciel ne répond pas, forcer par matériel. Bornes exploratoires T3 de 3,207 à 5,343 s depuis le début de l’appui. Après défaut ou forçage, maintenir l’inhibition jusqu’au relâchement et nouvel appui. Un bouton maintenu depuis la mise sous tension reste ignoré. Une touche se bloquant après armement peut imiter un premier appui volontaire, puis doit conduire à un seul arrêt forcé.
- 96 traces vérifiées par assertions sur les extrêmes T3, dont rebond, appui coincé, perte de santé, nouvel appui et USB variable. L’entrée USB ne commande rien par construction. Ces essais spécifient la logique attendue. Ils ne valident ni le silicium ni la reconnaissance d’appuis avec rebonds répétés. Le compteur de durée continue repart à zéro sur interruption du contact.

## F2 et F7 · Résultats LTspice

Critères issus du [TPS63802, caractéristiques électriques](https://www.ti.com/lit/ds/symlink/tps63802.pdf) et de H27. EN au plus 0,4 V pendant tout arrêt établi, au moins 1,2 V en marche. Le seuil montant minimal de 1,07 V sert à repérer un risque de démarrage. Son franchissement ne prouve pas une sortie de 3,3 V. Les simulations portent sur EN, sans modèle interne AXP ni convertisseur dans ces bancs. Les niveaux forcés et les fenêtres comprimées sont des injections de panne.

|Banc|Cas|Résultat déterminant|
|---|---:|---|
|veilleH39|72|Diviseur H27, résistance ±1 %, fuite ±1 µA, charge 100 pF et couplage USB 2 pF supposé. Une commande parasite de 3,06 V pendant 10 µs donne 0,964 à 1,181 V sur EN. 12 cas sur 24 atteignent 1,07 V.|
|serieH39|96|Q391 en série après R89 et grille sur SAFE. Sans capacité ajoutée, libération de SAFE jusqu’à 3,913 V sur EN et excursion négative de −1,685 V à la coupure dans le modèle sans écrêtage. Avec 10 nF, maximum à la libération de 0,368 V, mais 0,534 V à froid.|
|rappelH39|96|Avec 9,5 nF, rappel de 100 ou 39 kΩ et C81 préchargé, EN peut dépasser 0,53 V. Avec 10 kΩ, maximum de 0,339 V pendant les fenêtres interdites, mais REL peut encore atteindre 4,58 V à la libération.|

Dans veilleH39, gate 0 reproduit une autorisation qui suivrait les événements indésirables, pas une mesure du PMIC. Les stimuli attach, recovery, irq, stuck et restart conduisent tous au franchissement de 1,07 V. Gate 1 rejette ces événements mais suit SYS sous 2 V et atteint 0,982 V à froid. Gate 2 impose idéalement la commande basse dès zéro. Il reste sous 0,172 V à l’arrêt et au-dessus de 1,224 V en marche, y compris lors du retrait USB. Cette dernière mesure fixe la cible pour la logique réelle.

Le [MAX811T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) recommande 100 kΩ sous 1 V. Tester également une charge préalable de C81 à la tension haute, sans écrêtages ni retour d’alimentation du circuit intégré. La libération après 1 ms est un stress artificiel, très anticipé par rapport aux 140 ms minimales spécifiées. Le banc force des niveaux de sortie et ne reproduit ni la courbe de courant ni toutes les combinaisons de tolérances. Le rappel 10 kΩ consomme environ 370 µA sous 3,7 V lorsque SAFE reste haut. À 4,8 V, avec REL initialement déchargé, la demande théorique à pleine tension atteint 603 µA via 10 et 39 kΩ, au-delà du point de caractérisation VOH à 500 µA. Le modèle MOS de [H24](../24-front/README.md) reste approché. Écarter ce surcoût de trois poses et 19,93 mm² cumulés, avec risque de retour sur SAFE et de réarmement non maîtrisé.

## Reproduction et acceptation

Exécuter les trois .cir avec LTspice en mode batch puis python3 controle.py et python3 gestes.py. Les fichiers CSV donnent les mesures SI. Pour le témoin Q391, exécuter python3 schema.py puis python3 placement.py sous KiCad 9. Projection temporaire 42 × 19 mm, quatre couches, passifs 0402 et 0603. Le schéma reprend le noyau H27 avec les temps T3 et les trois pièces en essai. Les interfaces de H32 restent externes à cette feuille. ERC nul et 81 broches conformes. DRC à 0,15 et 0,20 mm sans infraction géométrique ni écart de parité. Les 53 connexions internes ouvertes donnent le code 5 attendu. Aucun essai de fabrication ni contrôle de parité de carte complète.

Avant de libérer le schéma produit, capturer simultanément VBUS, SYS, EN, V33, CHIP_PU et les rails caméra sur carte vierge puis programmée. Déclencher aussi sur les impulsions courtes de EN et V33. Balayer les deux orientations du port, source de données active, retrait et réinsertion rapide, batterie vide puis reprise à 3,3 V, batterie pleine, fin de charge et recharge, interruption pack, bouton coincé, IRQ basse et défaut PG pendant le masque. Vérifier le courant réellement autorisé, la terminaison et la reprise sur le courant cellule. Une seule impulsion de réveil élimine le montage. Documenter la bande passante, la durée de capture et les seuils. Aucune mesure physique effectuée.
