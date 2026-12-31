# 50 · Interface complète de la caméra

[Projet KiCad](KiCad/Commandes/Principal.kicad_pro) · [16 signaux](interfaces.csv) · [Nomenclature des trois cartes](ensemble.csv) · [Assemblage](Cyclope-Commandes.blend) · [Mesures LTspice](bilan.txt)

**Décision pour le prototype** — Conserver le routage et les rappels R303 et R304 de 2,2 kΩ. Les seize signaux de caméra ont un chemin complet entre les broches prévues, avec l’adaptateur correspondant. Le [DRC](Commandes-drc.rpt) recense encore deux connexions absentes, TP12 sur BAT et R403 sur INT_N. Suspendre la fabrication.

## 1. Du besoin au schéma

L’ESP32-S3 doit pouvoir initialiser le capteur et le maintenir au repos pendant les transitions. Les GPIO12 et 13 arrivent sur A7 et A6 de U302. Quand U302 est inhibé, les résistances côté caméra fixent seules les états externes étudiés au [lot 49](../49-capteur/README.md). Lorsque U302 est actif et les GPIO flottants, ce sont R303 et R304 qui imposent les entrées. Le GPIO14 rejoint U303.1 et R309 pour les données du bus de configuration. Garder OE_N haut pendant les transitions d’alimentation et configurer les GPIO avant de l’abaisser.

|Preuve KiCad|Résultat|
|---|---|
|[Témoin 10 kΩ](Initial-drc.rpt) et [ERC](Initial-erc.rpt)|Deux ouvertures hors caméra. Aucune violation de géométrie ni de parité.|
|[Variante 2,2 kΩ](Commandes-erc.rpt)|Même tracé. Aucun défaut ERC. La netlist confirme les correspondances logiques des seize GPIO et les deux côtés de chaque adaptateur.|
|[Cuivre](reseaux.csv)|SIO_D 13,46 mm et SIO_C 13,60 mm avec trois vias chacun. RESET_ESP 10,57 mm et PWDN 33,01 mm en cumulant les dérivations.|
|[Perçages](vias.csv)|299 vias dont 72 en plage, marge minimale calculée 75 µm. Faire confirmer le remplissage et la métallisation par JLCPCB.|
|[Distances USB](chemins.csv) et [Blender](contacts.csv)|Longueurs inchangées pour les deux orientations. Seul contact des volumes avec la réserve thermique de U4. Les essais de vibration et de dissipation restent requis.|

## 2. Essais fonctionnels et limites

**F3 et IN14.** Le [banc de repos](repos50.cir) place les deux GPIO en haute impédance après 1 µs. À VCCA stable de 3,3 V, le [SN74AXC8T245, §5.3 et §7.3.4](https://www.ti.com/lit/ds/symlink/sn74axc8t245.pdf) demande au moins 2 V à l’état haut et au plus 0,8 V à l’état bas. La marge calculée est le minimum de PWDN − 2 et 0,8 − RESET_ESP. Le modèle garde le rappel interne typique de 288 kΩ ou explore 144 kΩ. Il combine ±1 %, 10 ou 60 pF plus pistes et vias, 0 ou 10 µA et quatre résistances de fuite vers les niveaux opposés.

|Rappels|Échecs après 1 µs|Échecs après 8 µs|Courant crête des deux rappels en commande|
|---|---|---|---|
|10 kΩ|37/64|32/64|0,687 mA|
|2,2 kΩ|0/64|0/64|2,996 mA|

À 10 kΩ de fuite, la marge minimale de la seconde variante est 185 mV à 1 µs. Le surcoût maximal estimé en commande est d’environ 7,6 mW, soit 15,2 mWh sur deux heures continues. Les références C25879 passent de six à huit et C25744 de 22 à 20, sans ajout de référence. Mesurer l’autonomie réelle avec la vidéo. IN14 reste ouvert en attendant mesures à froid, en coupure, en redémarrage et sous humidité.

**Configuration.** Le [TCA9406, §7](https://www.ti.com/lit/ds/symlink/tca9406.pdf) possède des rappels internes et une accélération des fronts. Le [banc SCCB](sccb50.cir) encadre la montée par deux hypothèses, sans accélération et avec 60 Ω pendant 30 ns. Les 160 cas incluent 8 et 12 kΩ internes autour de 10 kΩ, une commande basse côté ESP et un chemin passant de 50 Ω. À 100 pF par côté, la montée maximale de 30 à 70 % passe de 304 à 5,3 ns suivant l’hypothèse. À 400 pF, elle atteint 1,17 µs sans accélération. Le transistor de passage est modélisé ouvert dès le relâchement. Le comportement pendant un acquittement du capteur et la forme des fronts doivent être vérifiés au banc. Démarrer à 100 kHz.

**F4.** Après déplacement du via PCLK, les [216 cas de données](donnees50.csv) donnent au minimum 19,86 ns avant échantillonnage et 18,87 ns après à 20 MHz sous l’hypothèse de fronts opposés. À 40 MHz ces fenêtres tombent à 7,36 et 6,37 ns. Retirer les besoins réels de l’ESP et la gigue mesurée avant de conclure. Les [192 cas de fronts](fronts50.csv) conservent 22 Ω en série comme compromis à mesurer. La plage simulée côté ESP sur PCLK, HREF et VSYNC va de −0,105 à 3,405 V. Les risques de sous-tension transitoire côté capteur du lot 49 restent ouverts. Aucune de ces mesures ne démontre le débit vidéo.

**F2 et F3.** Les commandes statiques empruntent In4 à proximité de BAT et VIO. Le [calcul de résistance](plans50.py) compare le cuivre rempli par KiCad avant et après, avec deux maillages et le solveur du lot 31. À 18 µm et au pas de 50 µm, BAT passe de 24,044 à 24,056 mΩ. VIO passe de 7,58 à 7,81 mΩ vers le via (274, 361) et reste à 3,00 mΩ vers la nappe. L’écart entre maillages dépasse certaines variations entre lots. Interpréter les ordres de grandeur. Les [48 simulations](cuivre50.csv) utilisent le pas de 100 µm avec 15 ou 18 µm de cuivre à 20 ou 70 °C. Les maxima du lot 50 sont de 54,69 mV à 1,5 A sur BAT et 1,62 mV à 140 mA sur VIO. Ces chiffres excluent les accès externes, les fûts, les connecteurs et la cellule. Vérifier la tension sur J3, U101 et J2 en émission radio.

## 3. Rejouer les contrôles

Depuis ce dossier, reconstruire les variantes en répertoires temporaires. Les scripts de mesure lisent la carte conservée dans KiCad/Commandes.

```bash
bash verifier.sh "$(mktemp -d)" --initial
bash verifier.sh "$(mktemp -d)"
python3 controle.py
python3 mesurer.py
python3 chemins.py
python3 plans50.py
python3 enveloppes.py
blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py
```

Calculer les cinq fichiers .cir en batch avec LTspice et lancer python3 essais.py. Les 744 simulations sont des modèles de sensibilité. Actualiser les longueurs et les résistances des modèles après modification du cuivre.
