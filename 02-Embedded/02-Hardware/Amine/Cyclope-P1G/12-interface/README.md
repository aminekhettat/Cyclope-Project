# 12 · F3 et F4 · Contrat entre l’ESP32-S3 et la caméra

**Aucun flash.** Le [tableau de câblage](affectation.csv) relie les signaux du logiciel à la netlist de la [carte expérimentale](../07-usb/KiCad/P1A.kicad_pro). Ne pas confondre numéro de pastille du module, numéro GPIO et contact de nappe. Par exemple la pastille 19 du module commande GPIO11, puis l’horloge rejoint le contact 13 de la nappe via R32.

## Vérification logicielle

La révision logicielle 756007d9e6e87e9ba475547e8f61445663f08558 désactive PWDN et RESET et assigne quatorze autres signaux à des broches différentes. [verifier.py](verifier.py) relit le schéma par KiCad, vérifie le module N16R8, R32 et R33, les 16 GPIO et les contacts J2 puis génère le [profil de travail](profil.h.txt). La comparaison rejette chacune des 120 permutations de deux valeurs du profil. L’essai couvre la cohérence du fichier et du schéma. L’orientation physique et le plan de la nappe restent à confirmer.

Exécuter python3 verifier.py depuis ce dossier. Pour compiler aussi, ajouter en argument le chemin du clone de la branche ESP32CAMSW à cette révision. Arduino CLI doit disposer de esp32:esp32 4.0.0 et des dépendances du projet. Le programme copie le sketch dans un répertoire temporaire, remplace les macros et bloque setup et loop avant utilisation. Le [journal](compilation.log) contient deux avertissements sur HTTP_ANY et un commentaire multiligne. La taille réduite découle de l’élimination de code inutilisé. Pour le budget flash utiliser la [compilation intégrale de référence](../01-validation/Entrees/Compilation.log). Aucun binaire de ce diagnostic n’est conservé. La branche logicielle d’origine reste intacte.

## Interface à vérifier sur un banc séparé

[Schéma](Interface.pdf) · [Nomenclature](nomenclature.csv) · [ERC](erc.rpt). Les connecteurs représentent un banc logique et les repères sont locaux. Les lignes du monobloc 07 restent directement reliées au module. Aucune isolation n’y est encore implantée.

- Deux [SN74AXC8T245](https://www.ti.com/lit/ds/symlink/sn74axc8t245.pdf) en [TSSOP-24](https://jlcpcb.com/partdetail/SN74AXC8T245PWR/C882718) placent VCCA côté ESP. U1 dirige huit bits de B vers A. Sur U2, DIR1 bas et DIR2 haut dirigent les synchronisations vers l’ESP et XCLK, RESET et PWDN vers la caméra. Le tableau 7-1 est déterminant pour le sens des groupes. Les entrées inutilisées sont rappelées vers zéro. OE_N haut bloque les sorties.
- Le [TCA9406](https://www.ti.com/lit/ds/symlink/tca9406.pdf) en [VSSOP-8](https://jlcpcb.com/partdetail/TexasInstruments-TCA9406DCUR/C840107) place VCCA côté caméra. Son autorisation est active à l’état haut et référencée à VIO. La maintenir basse pendant les transitions. Alimenter les deux domaines, imposer XCLK bas, RESET bas et PWDN haut, valider la commande puis autoriser les échanges. Vérifier la tension sur toutes les E/S lors des coupures dans les deux sens.
- La commande des deux autorisations provient du banc. La future carte exige un séquenceur et une reprise du placement. Les trois boîtiers et leurs passifs ne sont pas inclus dans le contrôle d’encombrement précédent.

## Lire les simulations

Les [27 essais DVP](dvp.csv) évaluent un bit avec deux délais indépendants de 0,5 à 5 ns dans le sens B vers A sous 1,8 V, une résistance de 40 Ω et 10 à 50 pF. Hypothèses de changement au front descendant et d’échantillonnage au front montant. À 20 MHz le temps minimal avant échantillonnage vaut 19,11 ns, puis 6,61 ns à 40 MHz. Il faut encore déduire le temps de sortie réel du capteur, les délais de piste, la gigue et les exigences du récepteur. Les seuils de mesure sont conventionnels. Aucune fréquence n’est qualifiée. Une mesure de l’œil sur les huit bits avec la nappe réelle est nécessaire.

Les [24 essais de bus](bus.csv) simplifient chaque face à un rappel interne de 10 kΩ, une charge de 25 à 150 pF et un conducteur de 30 Ω à l’état bas. Les accélérateurs de fronts et le couplage des côtés sont exclus. Sans rappel externe la montée maximale atteint 1,27 µs. Avec 4,7 kΩ elle descend à 406 ns et avec 2,2 kΩ à 229 ns. Cette dernière option réclame jusqu’à 3,33 mA cumulés. Essayer d’abord 4,7 kΩ et 100 kHz. Les seuils de 1 µs et 300 ns du [guide I²C de NXP](https://www.nxp.com/docs/en/user-guide/UM10204.pdf) servent de comparaison. Vérifier séparément les contraintes SCCB du capteur et les rappels existants R24 et R25 pour éviter leur duplication.

Rejouer python3 schema.py avec KiCad 9, LTspice -b sur bus.cir et dvp.cir puis python3 mesures.py. ERC sans défaut et 136 broches raccordées vérifiées. La validation finale nécessite le test sur prototype des modes hors tension, de la capture, de la fraîcheur des images et de la reprise après incident.
