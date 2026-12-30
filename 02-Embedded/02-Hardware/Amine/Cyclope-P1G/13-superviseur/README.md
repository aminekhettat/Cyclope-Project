# 13 · F2 et F7 · Empêcher le retour de marche pendant la charge

**Recommandation de banc** — alimenter les mémoires du bouton sur 2,8 V régulé et surveiller SYS avant cette régulation. [Projet routé](KiCad/Protege/Protege.kicad_pro) · [Schéma](Protege.pdf) · [37 composants](bom-Protege.csv) · [ERC](Protege-erc.rpt) · [DRC et parité](drc.rpt). Les 48 × 43 mm et 44 vias sont réservés au banc de caractérisation. Le monobloc reste distinct.

## Pourquoi le câble perturbe l’appui

Le [verrou 06](../06-relachement/README.md) interprète le front montant de NHOLD comme le relâchement d’un bouton qualifié. Si son alimentation monte de 3,2 à 4,4 V pendant l’appui, les seuils de la porte changent avant que le condensateur ait le temps de suivre. Le signal peut alors basculer sans relâchement physique.

Le [TPS3808G33](https://www.ti.com/lit/ds/symlink/tps3808.pdf) surveille SYS. Seuil nominal 3,07 V, plage indicative 3,024 à 3,116 V à ±1,5 %. Le circuit ne remplace ni la protection de la cellule ni le contrôle du niveau réel sur le module ESP. R14 de 100 kΩ vers SYS sélectionne un délai de libération de 180 à 420 ms. MR_N accepte une demande d’arrêt à drain ouvert sur J1.3. RESET_N tire SAFE à zéro. Le rappel haut R13 doit rester côté superviseur et le rappel bas R8 côté récepteur. Si le silicium cesse de tirer la sortie vers le bas sans rupture de la liaison, cette topologie peut encore autoriser la marche. Qualifier ce défaut.

La [variante régulée](Regule.pdf) ajoute un [TLV75528P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) à la [variante brute](Brut.pdf). Le diviseur de validation consomme environ 25,5 µA à 2,8 V, hors courant du régulateur, du superviseur et des portes. Vérifier le budget de veille total. Références JLCPCB [C43698](https://jlcpcb.com/partdetail/TexasInstruments-TPS3808G33DBVR/C43698) et [C2868951](https://jlcpcb.com/partdetail/TexasInstruments-TLV75528PDBVR/C2868951).

## Essais et décisions

- [84 essais couplés](superviseur.csv). Les sept situations couvrent le câble seul, le maintien avant démarrage, le geste neuf, un défaut après démarrage ou pendant le geste, une chute de SYS et le bouton coincé. Six combinaisons par topologie font varier capacité, seuil, hystérésis et délai du superviseur. Sans geste ou avec contact maintenu initialement, pas de départ. Sur un appui neuf, la version brute dépasse 0,4 V avant le relâchement dans 5 cas sur 6. Même problème en cas de blocage après armement. La version stabilisée respecte les 42 fenêtres de contrôle.
- [72 essais de variation résiduelle](ondulation.csv). Aucun franchissement avant relâchement sur 12 essais à chaque amplitude de 10, 50, 100 et 200 mV. Deux à 300 mV et quatre à 500 mV. Ces valeurs sont des sensibilités du modèle. La variation admissible du produit reste à qualifier à l’oscilloscope.
- [108 injections sur EN](injection.csv). Les couplages de 1 à 100 pF et les résistances de fuite de 100 kΩ ou 10 MΩ sont des hypothèses. Les fronts montants durent 20 ns à 100 µs, avec commande basse ou haute impédance. Une tension supérieure à 0,4 V sort de la spécification OFF. Le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) spécifie le niveau haut dès 1,2 V et un seuil montant de 1,07 à 1,13 V.

|Schéma|R7 / R9 / C4 nominal|Cas hors limite OFF|Pic de EN|
|---|---|---:|---:|
|[Régulé](Regule.pdf)|10 kΩ / 100 kΩ / 1 nF|22/36|2,635 V|
|[Essai intermédiaire](Dix.pdf)|1 kΩ / 10 kΩ / 10 nF|9/36|0,479 V|
|[Retenu pour banc](Protege.pdf)|1 kΩ / 5,1 kΩ / 10 nF|0/36|0,256 V|

La capacité effective est prise à 60 %. Vérifier au retrait les excursions négatives, dont −0,085 V sur la variante retenue. La nouvelle commande consomme environ 0,46 mA en marche. Les [42 essais combinés](protege.csv) avec fuite de 100 kΩ et 100 pF respectent les fenêtres. La tension minimale calculée pendant la marche attendue est de 2,36 V. La mesure de fin de marche attendue est un maximum, insuffisant pour prouver la continuité du service.

**Contre-vérification du convertisseur** — le [modèle TI du TPS63802](../01-validation/Bancs/Replay/TPS63802_TRANS.LIB) reçoit deux fronts USB de 5,25 V et SYS imposé de 3,2 à 4,4 V, RUN flottant. Sur [200 µs](insertion.log), EN culmine à 0,256 V, la sortie à 0,223 mV. Aucun démarrage observé. LTspice avertit que le coefficient d’émission de certaines diodes est petit. Le modèle constructeur exclut courants de repos et température.

## Ce qui reste à qualifier

Les délais de défaut sont imposés et la chute de SYS est synchronisée dans le banc. Le modèle ne simule ni la décision analogique réelle du superviseur ni le chargeur complet. L’hystérésis ne porte que sur la voie HOLD. Tester les alimentations lentes, les défauts brefs, les seuils réels, la restitution après décharge complète, les E/S et l’absence de pack. Vérifier également l’arrêt ordonné en marche, le blocage de la commande et la coupure de la caméra avant disparition de V33. Le délai de blocage de l’étape 06 reste à corriger.

Exécuter bash routage.sh avec les dépendances du lot 06, puis python3 generer.py. Pour LTspice -b, copier les .cir dans un dossier temporaire avec TPS63802_TRANS.LIB de la revue initiale. Replacer les journaux ici puis lancer python3 verifier.py. Les quatre schémas sont distincts et seul le dernier est routé.
