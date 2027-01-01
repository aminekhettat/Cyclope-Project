# H107 · Peut-on isoler les quatre commandes avec un seul circuit ?

**Décision avant routage.** Aucun ajout au produit. Le TMUX1511 réduit la durée du retour en panne mais laisse remonter RESETB si KILL disparaît. Le TMUX1574 permet de forcer RESETB, sans résoudre le délai de détection. Garder les [quatre rappels commutés H85](../85-ov3660/README.md) et les protections H60 dans le témoin. Les onze retours vidéo relèvent des essais H102 à H105. Aucun de ces commutateurs ne traduit les niveaux.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Mesures](verification.txt) · [Catalogue JLCPCB](catalogue.csv) · [Schéma de comparaison](DVP.pdf)

## Méthode

Les trois bancs LTspice 26.2.1 utilisent des équivalents RC à 27 °C, sans macro-modèle fabricant. Les valeurs sont des hypothèses de calcul vérifiables. Elles ne couvrent ni les diodes réelles du WROOM ni les dispersions thermiques. Générer les circuits avec `python3 banc.py` et `python3 reset.py`, lancer chaque fichier .cir en mode batch puis exécuter `python3 -B controle.py`. Le script recoupe les mesures avec les diviseurs, la montée RC et le délai avant injection.

### 1. Bus actif

[108 cas SCCB](sccb.csv). Tirage 1 485 ou 1 515 Ω côté capteur, DOVDD 2,673 ou 2,884 V, capacité totale hors commutateur de 35, 75 ou 120 pF. Répartition égale aux extrémités, 4,5 Ω en série et capacité en conduction ajoutée. Les sorties basses sont modélisées par 65 Ω côté ESP et 150 ou 250 Ω côté caméra. Les fronts partent à 100 ns. Les temps suivants sont comptés depuis le relâchement à 75 pF, maximum par colonne.

|Variante|Montée 30–70 %|Accès à 2,59875 V|VOL ESP vu caméra|VOL ACK 150 Ω vu ESP|
|---|---:|---:|---:|---:|
|Direct|96,3 ns|402,5 ns|121 mV|265 mV|
|1511 +6 pF|104,1 ns|434,9 ns|129 mV|265 mV|
|1574 +12 pF|111,8 ns|467,1 ns|129 mV|265 mV|

Avec 250 Ω, VOL atteint 416 mV, soit 16 mV au-dessus du critère de banc de 400 mV. À 120 pF le 1574 atteint le seuil ESP en 709 ns. La marge haute statique idéale est de 74,25 mV à V33 = 3,465 V, avant bruit, fuites et écarts de masse. À V33 = 3,6 V il manque 27 mV. Commencer à 100 kHz et mesurer aux deux extrémités sur nappe maximale. Contrôler aussi les rappels internes et les parasites de Q601 sur PWDN séparément. Ces résultats ne valident pas la réception sur toute la gamme.

### 2. Perte du 3,3 V

[27 cas](injection.csv). Reprise de H106 avec quatre chemins identiques actifs, DOVDD maintenu à 2,884 V, seuil de conduction V33 + 300 mV, 1 550 Ω par chemin avant interrupteur. SYS supposé stable au-dessus de 2,5 V. Détection à 3,0 V après décharge exponentielle depuis 3,3 V, délais hypothétiques de 0, 20 ou 100 µs, puis 55 ou 350 ns de transition. Les valeurs TI à charge spécifiée ne garantissent pas la fin de conduction sur la carte. L’ouverture est idéale en 1 ns, sans fuite ni couplage capacitif.

Pour 1 Ω et 16 µF, la fenêtre après franchissement de 3 V vaut RC × ln(3/2,584) = 2,388 µs. Avec 20 µs de détection, les pics totaux atteignent 4,44 et 4,48 mA, pour 46,32 et 47,64 nC sur 10 ms. En direct, 6,65 mA et 66,38 µC sur la même durée. Le 1511 laisse 2,33 µs au détecteur dans ce cas. À 6 Ω et 44 µF, les deux variantes évitent la conduction dans le modèle à 20 µs. Sans limite d’injection qualifiée et sans délai maximal établi pour U81, le risque reste ouvert.

### 3. État de repos et remise sous tension

[27 cas indépendants](repos.csv). Deux tests distincts par ligne du tableau, maintien de RESETB tiré à 2,884 V via 1 485 Ω après perte de KILL et confrontation hypothétique d’un GPIO actif haut à la branche de repos. À 2 µs, RESETB atteint 2,884 V en circuit ouvert et 8,71 mV avec 4,5 Ω vers GND. Un ajout de 1 kΩ sur RESETB le laisserait à 1,164 V, à écarter.

Sur le 1574, envisager D3 côté RESETB, S3A à GND, S3B côté GPIO12, EN actif et SEL piloté par CHIP_PU. Garder KILL côté caméra. Pour les trois autres voies, D côté ESP, B côté caméra ou Q601. La connexion des A à la masse expose un GPIO configuré par erreur à 3,465 V via 30 Ω à une demande théorique de 100 mA, au-delà des 25 mA continus du commutateur. Ne pas reproduire ce conflit sur carte. Trois résistances distinctes de 1 kΩ vers GND limiteraient la demande à 3,35 mA par broche dans ce modèle. Valider le comportement au démarrage et le passage en haute impédance avant toute sélection.

Sur le 1511, les quatre SEL en parallèle peuvent représenter 8 µA de fuite cumulée au budget pessimiste. Avec R14 de 100 kΩ et U81 flottant, compter jusqu’à 0,8 V avant rappels internes, au-delà du bas garanti de 0,45 V. Essayer 47 kΩ à 1 % (0,380 V hors autres fuites) en vérifiant la charge de U81. Un retour de CHIP_PU seul ne doit pas réarmer H60. Enregistrer simultanément SYS, V33, CHIP_PU, RUN, RESETB, PWDN et XCLK pendant panne et rétablissement. Exiger une nouvelle autorisation complète et vérifier la perte de SYS avec DOVDD encore chargé.

## Surface et coût

Données issues des fiches [TI TMUX1511](https://www.ti.com/lit/ds/symlink/tmux1511.pdf) et [TI TMUX1574](https://www.ti.com/lit/ds/symlink/tmux1574.pdf). Sous SYS permanent, ajouter respectivement 37 ou 40 µA typiques aux conditions de fiche, hors commandes. La protection hors alimentation donnée à VDD nul ne couvre pas toute la descente de SYS. Le 1574 RSV coûte 0,8633 à 1,6102 USD hors découplage et résistances. Vérifier la disponibilité au devis.

[Projection KiCad 1511](kicad.txt) sur copie sans pistes, deux placements dont un 100 nF 0402, 15,74 mm² de rectangle englobant, 0,3437 à 0,6262 USD hors pose. Les 29 broches du banc sont vérifiées. ERC, géométrie à 0,15 et 0,20 mm et parité sans erreur. Sept connexions restent à router dans la projection. J0 représente les interfaces du banc. Le pas de 0,4 mm et le motif RSV0016A restent à confirmer par JLCPCB. Cette projection ne constitue pas un PCB de production.
