# 06 · F7 · Commander la marche au relâchement

**Candidat pour un banc isolé.** [Schéma](Verrou.pdf) · [projet](KiCad/Verrou.kicad_pro) · [brochage et références](nomenclature.csv) · [mesures](mesures.csv).

## Principe à vérifier sur l’oscilloscope

1. SAFE reste à zéro pendant le démarrage. Après sa validation, le relâchement filtré arme U2. Si le bouton est déjà enfoncé, la bascule reste inhibée.
2. Un appui suffisamment long fait descendre NHOLD. Contrairement au [banc précédent](../05-verrou/README.md), U2.11 reçoit NHOLD au lieu de PRESS. La demande devient effective au front montant de NHOLD, après relâchement. L’utilisateur doit donc relâcher pour obtenir une réponse.
3. En cas de blocage en marche, le temporisateur efface ARM et RUN. C9 passe à 10 µF comme C7 et C8, ce qui supprime une valeur différente dans cette banque. La constante nominale vaut 200 kΩ × 30 µF = 6 s. Le temps de franchissement dépend du seuil. Changer simplement la capacité ne donne pas une minuterie précise.

## Essais et décision

|Essai LTspice|Cas|Résultat dans les fenêtres mesurées|
|---|---:|---|
|geste|48|Les six appuis de 1,8 s démarrent puis les six gestes suivants arrêtent. Aucun départ avant relâchement, y compris au blocage initial. Après défaut puis nouveau geste, 6/6 marches.|
|croise|54|À 3 V, neuf couples de dispersions appui et minuterie pour chacun des scénarios 1, 2, 4, 5, 6 et 7. Critères satisfaits.|
|coince|6|Après une première marche, contact bloqué à t = 5 s. Passage de EN sous 0,4 V entre t = 7,151 et 15,049 s. Le délai atteint 10,05 s. À 3 s après blocage, quatre cas encore actifs.|

Les 108 lignes passent le contrôle des fenêtres dans [controle.py](controle.py). Il vérifie OFF ≤ 0,4 V et un pic de marche supérieur à 2 V dans les fenêtres attendues. Un pic ne garantit ni la durée utile ni l’absence de glitches entre fenêtres. Une cible exploratoire de coupure en trois secondes serait manquée dans quatre cas sur six. Conserver le déclenchement au relâchement pour étude. Ne pas figer la minuterie.

Le banc de 48 × 32 mm comporte 30 composants et deux couches. La première implantation comporte 44 vias. [ERC](erc.rpt) et [DRC avec comparaison au schéma](drc.rpt) sans anomalie. La carte ne rentre pas dans le boîtier. Elle sert à isoler la fonction avant intégration.

## Rejouer

- Depuis ce dossier, exécuter python3 essais.py puis LTspice -b sur chacun des trois .cir. Lancer python3 controle.py. Le générateur et le lecteur réutilisent l’étape 05.
- Exécuter python3 schema.py avec KiCad 9.0.8 puis bash verifier.sh avec pcbnew, NumPy et les empreintes KiCad sous /usr/share/kicad. Ces commandes régénèrent les fichiers de travail. Le routeur A* utilise une grille de 0,2 mm, pistes et isolement à 0,16 mm et vias de 0,5 mm percés à 0,3 mm.
- Relier J1.1 à une source de laboratoire limitée, J1.2 à la masse, J1.3 au générateur SAFE, J1.4 à un contact sec vers la masse. Observer EN et ARM aux broches 5 et 6. Ne raccorder ni cellule ni USB directement.

Les hypothèses du banc 05 restent applicables. Tester la tolérance de chaque RC, le relâchement rebondissant, les défauts pendant le retour du bouton, les seuils et le courant propres au silicium. Le superviseur externe reste à concevoir. Aucune clôture de F7 sur la seule simulation.

## 06b · Révision des retours

Les pistes de masse restent nécessaires. La tentative de les supprimer en comptant uniquement sur les deux remplissages a laissé sept liaisons manquantes. La version conservée associe pistes et plans sur les deux faces. Les dérivations rejoignent un point proche du cuivre déjà tiré. Les vias passent de 44 à 42 et la longueur totale de 566,28 à 568,11 mm. Aucun défaut au DRC après remplissage.

[bornes.py](bornes.py) compare le commit a165935 et le PCB courant. Il additionne toutes les branches AON puis GND en série en ignorant les plans, sur cuivre de 35 µm et fûts de 20 µm. C’est une estimation pessimiste du cuivre, hors résistances de contact et pastilles. Le [banc LTspice](boucle.cir) fait varier version, courant et température. À 30 mA et 60 °C, le maximum théorique passe de 20,03 à 20,28 mV, sans gain démontré sur la chute continue. Les deux vias économisés et les nouveaux plans justifient l’essai sur banc. Vérifier la tension réellement disponible à chaque circuit et le rebond de masse au scope. Le test ne modélise aucune inductance de boucle.

Pour reproduire, lancer python3 bornes.py dans le dépôt complet, puis LTspice -b boucle.cir. Voir [longueurs](bornes.csv) et [12 mesures](boucle.log).
