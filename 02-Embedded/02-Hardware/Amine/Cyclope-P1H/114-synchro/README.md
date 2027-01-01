# H114 · Peut-on échantillonner une transition de ligne ou de trame ?

**Décision avant routage.** Garder XCLK à 24 MHz et PCLK à 10 MHz comme profil à essayer selon [H92](../92-horloges/README.md). Conserver le banc à trois TXU0104. Pour la première mesure, viser une rampe de 4 ns et un retour commun court avec masse continue. Aucun passif ajouté. Le réglage de la force de sortie OV3660 reste à corréler à la rampe mesurée. Décaler la lecture du S3 ne suffit pas à supprimer un front parasite.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Cas](cas.csv) · [Vérifications](verification.txt) · [Franchissements LTspice](fronts.txt)

## Ce que change la commutation des synchronisations

[H103](../103-extremes-video/README.md) maintenait HREF et VSYNC fixes. Ici les huit bits et HREF basculent ensemble. VSYNC évolue dans le même sens ou en sens inverse. Cette sollicitation électrique extrême ne représente pas nécessairement une trame JPEG légale. Les grilles diffèrent entre études. Les comptes décrivent des scénarios simulés, sans probabilité de panne associée.

| Entrée et charge | PCLK | Captures acceptées | Pire solde d’établissement | Pire solde de maintien |
|---|---:|---:|---:|---:|
| WROOM direct, 10 pF | 10 MHz | 480/972 | 28,68 ns | 31,28 ns |
| WROOM direct, 10 pF | 24 MHz | 480/972 | 5,38 ns | 7,94 ns |
| Avec hystérésis, 5,5 pF | 10 MHz | 942/972 | 15,96 ns | 18,05 ns |
| Avec hystérésis, 5,5 pF | 24 MHz | 510/972 | −7,37 ns | −5,29 ns |

Les soldes ne portent que sur les fenêtres calculables avec niveaux et fronts corrects. Le direct perd les 324 cas à 2,7 V par cadence. Le chemin adapté à 10 MHz perd 30 cas sur le contrôle de PCLK, tous à 35 Ω et 5 nH. À 24 MHz, 432 autres cas manquent de temps. Avec retour de 0 ou 2 nH à 10 MHz, 648/648 passent. Avec rampe de 4 ns à 10 MHz, 324/324 passent, y compris à 5 nH, avec au moins 18,68 et 18,05 ns après arrondi. Ces sous-ensembles se recouvrent. Les excursions atteignent encore −0,420 et +3,371 V sur le dernier sous-ensemble.

## Pourquoi conserver un risque ouvert

Le [second banc](rebondH114.cir) rejoue à 2,8 V le front descendant à 2 ns avec rampe de 1 ns, excursion de 5 à 95 % et commutation simultanée. Sur le réseau 4, la crête de rebond atteint 1,159 V. Avec les repères 0,56 et 1,08 V, LTspice donne deux franchissements montants à 4,606 et 52,805 ns. Les autres couples testés n’en donnent qu’un sur ce réseau.

Ces minima proviennent des caractéristiques du [TXU0104](https://www.ti.com/lit/ds/symlink/txu0104.pdf) à 2,3 V. Le minimum montant publié à 3 V vaut 1,48 V. Une garantie à 2,8 V et la propagation de cette impulsion à la sortie restent à établir. La simulation ne prouve donc aucun double comptage physique. Mesurer simultanément PCLK côté entrée et GPIO8, puis compter les pixels et vérifier les limites de ligne et de trame sur mire. Enregistrer HREF et VSYNC en fonctionnement réel, après reprise et changement de résolution. Relever les excursions et le courant de protection avant de statuer sur un amortissement.

## Domaine de calcul

- Lignes et masse commune de H103, conducteurs de 55 Ω, 40 mΩ de retour, 0, 2 ou 5 nH, pilote de 35 ou 65 Ω. Rampes de 1, 2 et 4 ns. Couples DOVDD et excursion haute de 2,7 V et 90 %, 2,8 V et 95 %, 3 V et 100 %. Niveau bas complémentaire. Aucun DOVDD à 3,3 V.
- Durée basse de PCLK à 40, 50 ou 60 % de la période. Décalage de −3, 0 ou +3 ns des dix sorties par rapport au front descendant. Ces bornes sont des hypothèses. Contrôle commun autour des deux fronts montants, y compris pour les synchronisations. Le pilote réel peut traiter VSYNC différemment.
- [Calcul](synchro.py) sur grille de 5 ps, garde de 35 ps autour du passage de seuil et retrait de 50 ps pour chaque marge. Déduction supplémentaire de 15,2252 ns pour le chemin adapté selon H103. Déduire encore les exigences internes du S3 et la gigue mesurée. Pas de modèle non linéaire de clamp, de diaphonie distribuée, ni de garantie sur température.
- LTspice 26.2.1 rejoue les 82 premières ns de deux combinaisons sur dix réseaux chacune. [Premier banc](synchroH114.log) à 24 MHz, bas 40 %, retard de 3 ns, rampe de 4 ns à 2,7 V. [Second banc](rebondH114.log) à 10 MHz, bas 50 %, retard nul. Écarts maximaux au calcul spectral de [1,502 mV](ecarts.csv) et [2,160 mV](rebond.csv) par excès sur 120 traces par banc, masse comprise. Les deux méthodes partagent les mêmes hypothèses physiques.

## Reproduction

Depuis ce dossier avec Python et NumPy, lancer `python3 generer.py`, puis LTspice en mode batch sur les deux fichiers CIR. Placer les journaux ici. Exécuter `python3 synchro.py`, puis `python3 recouper.py DOSSIER_RAW` et `python3 rebond.py DOSSIER_RAW` avec les CIR et RAW correspondants dans ce dossier de calcul. Comparer `python3 controle.py` à verification.txt. Aucun changement de schéma, de PCB ou de firmware produit.
