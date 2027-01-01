# H108 · Comparer V33 et DOVDD pour protéger les quatre commandes

**Écarter cette variante du produit.** Elle demande huit placements supplémentaires et ne couvre ni toutes les chutes rapides, ni le réarmement. Conserver le principe de séparation des lignes de repos et de la mise à zéro du capteur pour les essais suivants. Aucune modification du témoin.

[Exigences](exigences.md) · [Schéma du banc](DVP.pdf) · [AMDEC](AMDEC.csv) · [Contrôles](verification.txt)

## Fonctionnement proposé

Le [TLV7011DCKR](https://www.ti.com/lit/ds/symlink/tlv7011.pdf) compare V33/2 à DOVDD/2. Quatre 10 kΩ de 0,1 % permettent de rester dans la plage de mode commun sous SYS stable. Les deux diviseurs consomment 165 µA sur V33 à 3,3 V et 140 µA sur DOVDD à 2,8 V. Le premier reste actif en sommeil avec V33 maintenu, soit 3,96 mAh par jour sur ce rail avant conversion. Ajouter le courant propre des circuits.

Le [TMUX1574RSVR](https://www.ti.com/lit/ds/symlink/tmux1574.pdf) relie les quatre GPIO aux voies B quand SEL est haut et EN_N bas. Côté A, relier S1A, S2A et S4A à leurs communs respectifs maintient ces broches sur des réseaux définis sans court-circuiter les GPIO ni charger les commandes par trois résistances. Cette boucle est une hypothèse à qualifier auprès de TI. S3A force RESETB à la masse. EN_N reçoit le complément de RUN de [H60](../60-autorisation/interface.md) pour déconnecter les GPIO en veille. KILL et Q601 restent nécessaires. Comparer à EN_N fixé à zéro dans le banc de chronologie.

## Résultats LTspice 26.2.1

Les modèles sont comportementaux à 27 °C. Les temps de commutation sont imposés, les niveaux et les courants sont calculés. Aucun modèle fabricant du couple complet n’a été utilisé. Les décomptes correspondent à des cas de sensibilité, sans pondération statistique.

### Perte rapide de V33

[72 cas](injection.csv). DOVDD reste à 2,884 V. Les chemins de H107 valent chacun 1 554,5 Ω. Les deux rapports extrêmes valent 0,4995 et 0,5005. L’erreur de seuil de ±15 mV regroupe les hypothèses de décalage et de demi-hystérésis. L’instant de franchissement est précalculé sur une décharge RC libre. Le banc ajoute 50 ns de filtre estimés pour 5 kΩ et 10 pF, 0,26 à 2 µs de comparateur et 350 ns de sélection sous SYS ≥ 2,5 V. Le délai TI de 260 ns est typique à 100 mV de surcommande. Le scénario « seuil » part immédiatement du croisement corrigé, « 100mV » attend 100 mV supplémentaires avant de compter le délai. Ces scénarios ne bornent pas une rampe réelle.

|Décharge|Sans conduction à seuil 150 mV|Sans conduction à seuil 300 mV|Pic total maximal|
|---|---:|---:|---:|
|1 Ω et 16 µF|1/12|5/12|1,169 mA|
|6 Ω et 44 µF|6/12|12/12|0,282 mA|
|33 Ω et 44 µF|6/12|12/12|0,231 mA|

À 300 mV de conduction et 1 Ω, le cas 18 conserve 0,898 µs de marge. Attendre la surcommande dans le cas 19 fait perdre cette marge et donne 0,110 mA. Pour le même seuil, le pire pic de 0,783 mA se compare aux 4,48 mA de [H107](../107-isolation-commandes/README.md) à détection de 20 µs. Les deux seuils de conduction sont hypothétiques. La condition de coupure, calculée avant toute injection, devient approximative dès que les broches soutiennent V33. Un délai limite et une charge injectée admissible restent à établir.

### SCCB et chronologie

[36 cas SCCB](sccb.csv). Le modèle de H107 ajoute 12 pF de commutation et 6 pF de branche reliée en boucle. À 75 pF externes, 119,47 ns de montée 30–70 % et 499,22 ns pour atteindre le seuil WROOM. À 120 pF, 740,81 ns pour ce seuil. Le cas faible à 250 Ω reste à 416 mV au niveau bas. Ces temps ne couvrent pas les réflexions de nappe.

[24 chronologies](demarrage.csv). Origine locale du premier front ARM à 10 µs, sans deuxième front. Le délai de 12 ou 35 µs est inspiré de la fiche du commutateur sur 15 pF et 200 Ω. Le cas de 60 µs explore un dépassement. Mesurer la sortie effective de veille au capteur avant de compter le délai H60. RESETB reste sous 6 mV avant le défaut avec KILL actif.

À 90 µs, le scénario défavorable supprime les deux drains de maintien 1 µs avant la mise à la masse par S3A. RESETB atteint 2,882 V pendant cette fenêtre. Si RUN_N reste haut, il empêche également S3A de prendre le relais. En cas de retour de SEL avec autorisation mémorisée et GPIO13 bas, PWDN retombe sous 0,2 V à 155 µs sans nouveau front. Ce test force les états de défaut pour montrer leurs conséquences. Il ne démontre ni leur occurrence ni un démarrage complet du capteur. La perte simultanée de SYS reste hors domaine du modèle. En dessous de 1,6 V pour le comparateur ou de 1,5 V pour le commutateur, ne créditer aucune fonction active de maintien.

## Intégration et rejeu

[Catalogue JLCPCB](catalogue.csv) consulté sans commande. Huit placements sur quatre codes disponibles au relevé, 1,0992 à 2,076 USD hors pose. [Projection KiCad](kicad.txt) sur quatre couches, six passifs 0402. Le rectangle d’essai de 62,16 mm² inclut les espaces libres. Les 46 broches du banc sont vérifiées. ERC, géométrie à 0,15 et 0,20 mm et parité sans erreur. Les 17 liaisons manquantes correspondent à une projection sans pistes. J0 est une interface virtuelle. Le routage produit reste suspendu.

Exécuter séparément bus.py, perte.py et veille.py avec Python 3, puis les trois fichiers .cir dans LTspice en mode batch. Lancer `python3 -B controle.py` et comparer à verification.txt. Pour la projection, utiliser `python3 -B kicad.py` avec KiCad 9 dans une copie du dépôt. Les prochains essais doivent traiter la perte de la commande de reset à sa source et vérifier l’effacement effectif de RUN et KILL avant le retour de V33.
