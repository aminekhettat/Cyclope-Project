# H65 · Retour vidéo de l’OV3660 vers l’ESP32-S3

**Décision.** Garder les onze liaisons directes comme témoin prioritaire à qualifier. Elles restent sans garantie de niveau haut à 2,8 V. Écarter de la BOM de référence les trois TXU0104 PW étudiés ici. Ils ajoutent de la surface et leur marge temporelle reste insuffisamment établie. Ne pas abaisser le seuil système de 2,7 V. Aucun changement sur la carte produit.

[Critères](exigences.md) · [Mesures synchrones](marges.csv) · [Bilan temporel](bilan.csv) · [Comparaison BOM](budget.csv) · [AMDEC](AMDEC.csv)

## 1. Deux seuils à distinguer

Le [74LVC1G08 de H60](https://assets.nexperia.com/documents/data-sheet/74LVC1G08.pdf) combine GPIO11 et RUN à 24 MHz. Entre 2,3 et 2,7 V, les seuils garantis d’entrée sont 1,7 et 0,7 V. Entre 2,7 et 3,6 V, ils sont 2 et 0,8 V. Le passage à 2,7 V change les conditions de garantie. À la charge de référence du [module ESP32-S3](../16-dvp/README.md), 0,8 × 3,094 V laisse 475 mV au-dessus de 2 V, et 0,1 × 3,465 V reste 354 mV sous 0,7 V, hors bruit. Cette vérification porte sur GPIO11. Vérifier séparément RUN, la tension de sortie, les fronts et le comportement pendant perte de rail.

L’[OV3660](../48-veille/README.md) accepte une alimentation numérique E/S de 1,71 à 3 V selon sa table d’alimentation. La garantie VOH de 1,62 V donnée à DOVDD de 1,8 V ne se transpose pas à 2,8 V. L’ESP attend au moins 0,75 × VDD, soit 2,599 V sous 3,465 V. Diminuer le seuil système aggraverait la marge de l’interface directe. Les 31 cas de H64 où DOVDD descend sous 2,7 V sans contact dégradé présentent **tous** une tension toujours supérieure ou égale à 2,7 V au nœud i1, après l’interrupteur et avant la liaison. Une mesure côté carte ne suffit donc pas.

Pour chacun des 192 cas de [H64](../64-masses-nappe/README.md), le calcul reprend la différence de masse instantanée. Pour un facteur f, le haut vaut DGND + f × DOVDD local et le bas DGND + (1 − f) × DOVDD local. Sur les 96 cas sans défaut imposé, le minimum requis de f atteint **96,36 %** avant bruit et déformation des fronts. À 95 %, 48 cas manquent le niveau haut de l’ESP. À 90 %, tous le manquent. Ce sont des hypothèses de sensibilité. La charge réelle et la force du pilote doivent être confirmées.

## 2. Comparaison avec adaptation de niveau

Trois [TXU0104](https://www.ti.com/lit/ds/symlink/txu0104.pdf) à sorties trois états, un pour D0–D3, un pour D4–D7 et le troisième pour PCLK, VSYNC et HREF. Relier la quatrième entrée inutilisée à GND et laisser la sortie libre. Garder la porte MCLK séparée pour imposer le zéro. L’option [TXU0304](https://www.ti.com/lit/ds/symlink/txu0304.pdf) offre un canal inverse mais désactiver OE libère la sortie MCLK sans lui imposer zéro. Elle ne remplace donc pas seule la porte de H60.

VCCA sur DOVDD commuté, VCCB sur V33, OE actif haut sous autorisation avec un rappel commun de 10 kΩ à la masse. Sur perte, forcer OE bas avant disparition des rails. Le §7.3.5 du TXU0104 annonce une isolation si l’une des alimentations est sous 100 mV ou déconnectée et l’autre reste dans sa plage. Entre 100 mV et 1,08 V, ne pas déduire d’état de sortie de cette seule règle. Le rétablissement des deux rails avec OE haut ne réalise aucune mémorisation de défaut. L’essai des états intermédiaires et de la reprise reste ouvert. Au point de test à alimentation coupée, Ioff atteint ±2,5 µA par broche sur la plage étendue. Cette limite ne donne pas le courant global de veille.

### Incompatibilité du modèle RUT

La [fiche SCES937B](https://www.ti.com/lit/ds/symlink/txu0104.pdf), figure 4-3 et table 4-1, place VCCB en 11 et OE en 12. Le [modèle TI SCEM786](https://www.ti.com/lit/zip/scem786) place VCCB en 12 et OE en 7 sur le RUT. **Six désaccords** aux broches 7 à 12 dans le [contrôle](broches.csv). Le modèle ne doit pas servir de source de brochage. Les 14 broches du PW concordent. La simulation dérivée du modèle se limite à la sortie B1Y du PW.

### Conditions des simulations

* [27 cas de ligne](lignesH65.log) sur les onze longueurs historiques de [H16](../16-dvp/pistes.csv). Chaque cas injecte un échelon unitaire dans onze lignes indépendantes. Les fronts descendants sont obtenus par complémentarité du réseau linéaire. Trois coins de pilote, de charge et de nappe, résistances de 0,1, 22 et 47 Ω. Les modes 0 et 1 représentent l’entrée directe ESP et une entrée TXU à 5 pF. Le mode 2 isole l’effet d’un pilote fictif de 30 Ω sans nappe. Ce dernier reste un témoin. Aucune diaphonie ni conduction de protection simulée.
* [1 287 réponses dérivées](fronts.csv). Seuils ESP fixes à 2,59875 et 0,7735 V pour le stress sur les deux extrêmes. Pour le TXU, 1,92 et 0,56 V sont pris comme hypothèses d’après les points 3 V et 2,3 V de la table 5.5. Aucune garantie déduite entre les points. À f = 90 %, les [calculs synchrones](marges.csv) donnent au minimum 508 et 243 mV sur l’entrée TXU sans défaut injecté. Les échelons de ligne testent séparément les réflexions.
* [18 cas de sortie](sortie.csv). L’[équivalent de sortie PW](ibis.py) linéarise les tables de courant près des rails, reprend la pente 20–80 % et les parasites de la broche 13. Il ne reproduit ni l’intégralité du modèle IBIS ni la logique interne. L’absence de limitation non linéaire amplifie les excursions possibles. À 22 Ω, le minimum atteint −344 mV dans ce modèle. À 47 Ω, le franchissement final des seuils de sortie demande au maximum 3,522 ns.
* [24 cas de réseau](reseau.csv). Avec 47 Ω ±5 %, ajout hypothétique de 1 nH et 0,4 pF, deux couples 40 Ω / 126 ps et 70 Ω / 36 ps et charges de 8 ou 25 pF, le délai de sortie atteint 3,726 ns. Vérifier l’empreinte, la topologie isolée des quatre voies et les couplages avant toute sélection.

### Lecture des fenêtres

Le [calcul](fenetres.csv) retire d’une demi-période le dernier franchissement de seuil sur l’ensemble des lignes et 30 ps de garde numérique. Un front absent ou multiple invalide le cas. La table 5.10 du TXU donne 0,5 à 12 ns de A vers B sous VCCA de 2,3 à 2,7 V et VCCB de 3 à 3,6 V. La différence de 11,5 ns entre circuits constitue un stress. **La consigne de 2,8 V sort de cette table.** Une variante ALDO3 à 2,5 V ±3 % ramènerait VCCA dans la plage, les entrées tolérant 5,5 V selon §5.3. Elle exigerait un rail supplémentaire, la vérification des seuils réels, du démarrage, de l’isolation hors tension et du courant de retour.

À 24 MHz de PCLK, 24 des 54 scénarios directs et 48 des 54 scénarios TXU conservent une fenêtre positive dans le premier calcul. En ajoutant le délai de sortie entier aux 11,5 ns, hypothèse volontairement pénalisante pouvant compter deux fois une partie du front, le minimum TXU restant est 0,0156 ns. À 48 MHz, aucune fenêtre TXU ne reste positive avec le stress interboîtiers. Une marge positive ne garantit pas la capture. Il manque la phase réelle des données, leur dispersion, le temps de préparation et de maintien de LCD_CAM et la gigue. La fréquence de MCLK ne fixe pas celle de PCLK.

## 3. Coût, place et prochaine décision

Le [relevé JLCPCB](catalogue.csv) confirme les références et prix indicatifs à la date de lecture. Les [rectangles KiCad](empreintes.csv) mesurent les dégagements des empreintes candidates. Le calcul inclut trois PW, six condensateurs 100 nF, le rappel OE et éventuellement onze résistances 0402 ou trois réseaux 4 × 0402. La variante PW avec réseaux atteint 127 poses, 50 codes et 153,85 mm² supplémentaires, soit environ 19,3 % d’une face de 42 × 19 mm avant routage. Les trois RUT occuperaient seulement 10,2 mm² de corps hors dégagements mais restent bloqués sur la vérification du modèle. La comparaison de prix n’inclut pas le coût de pose.

**Essai discriminant.** Sur un module instrumenté, relever DOVDD, DGND et simultanément le signal étudié au départ et à l’arrivée. Pour chaque sortie, mesurer VOH et VOL réels et garantie constructeur, en charge aux températures extrêmes. Corréler PCLK aux données sous mire, par motifs alternés puis fixes, et au débit d’images demandé. Sur perte de V33 et de DOVDD dans les deux ordres, vérifier le courant injecté, les niveaux sur chaque GPIO et l’inhibition jusqu’au prochain geste valide. Rejeter le transfert direct si l’une des marges est insuffisante. Ne pas corriger cet écart en augmentant la tension du capteur sans arbitrage.

## 4. Reproduction

Utiliser Python avec NumPy et pcbnew. Lancer `python3 -B generer.py`, puis `python3 -B ibis.py chemin/TXU0104.ibs` avec le fichier TI original contrôlé par SHA-256, puis `python3 -B reseau.py`. Exécuter les trois circuits avec LTspice 26.2.1, conserver les RAW et LOG. Lancer `python3 -B controle.py chemin/lignesH65.raw`, `python3 -B marges.py dossier_RAW_H64`, `python3 -B implantation.py` et `python3 -B synthese.py`. Pour vérifier les résultats archivés sans traces binaires, lancer controle.py sans argument puis synthese.py. La lecture des empreintes n’est ni un ERC de schéma ni un DRC de carte. Il n’existe aucune nouvelle feuille produit dans cette étude.
