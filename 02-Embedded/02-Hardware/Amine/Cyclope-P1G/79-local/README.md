# F5 à F8 · Arrêter localement la caméra si le fil de vie se coupe

**Banc de comparaison uniquement.** Le chien de garde rejoint le verrou. Les fils V33, GND et MR_N ajoutés aux touches disparaissent. Le fil TP46 → J6 transporte le signal de vie. Si ce fil cesse de transmettre des fronts, la carte du verrou peut maintenant détecter la panne elle-même. La nouvelle ligne VALID constitue toutefois un point de défaillance commun. Ne pas homologuer ce montage pour un essai porté.

[Schéma](Verrou.pdf) · [Verrou 79](KiCad/Protege.kicad_pro) · [Principale 77](../77-parasites/KiCad/Marge/Principal.kicad_pro) · [Touches 21 Limite](../21-humidite/KiCad/Limite/Touches.kicad_pro) · [Sondes 67](../67-plages/Sonde/KiCad/Sonde.kicad_pro) · [Blender](Cyclope-Local.blend) · [Nomenclature groupée](ensemble.csv)

## 1. Lire le schéma

1. **Produit éteint.** U2.8 porte NRUN à 1. U8.3 désactive la surveillance. L’USB peut alimenter le chargeur sans donner l’ordre de marche. La simulation suppose un rail permanent AON régulé.
2. **Après relâchement du bouton.** NRUN tombe. U8 commence à compter. Le [STWD100NYWY3F](https://www.st.com/resource/en/datasheet/stwd100.pdf) attend une transition sous 1,12 à 2,24 s. Le logiciel doit livrer le premier front avant le minimum dans tous les démarrages admis.
3. **En marche.** Le chemin est GPIO38 → R404 de 330 Ω → TP46 → fil → J6 → U9.1 → U9.6 → U8.4. C18 de 3,3 nF et R26 de 2,2 kΩ filtrent le signal et le maintiennent bas si le fil est absent. Le premier canal de U9 adapte les niveaux à AON.
4. **Sur défaut.** Les sorties à drain ouvert de U8 et du [TPS3808](https://www.ti.com/lit/ds/symlink/tps3808.pdf) peuvent chacune tirer SAFE à zéro. U9.3 reçoit SAFE et U9.4 pilote VALID vers U3.1. La seconde voie à hystérésis évite d’appliquer la remontée lente du rappel directement à [l’entrée CMOS de U3](https://www.ti.com/lit/ds/symlink/sn74lvc1g08.pdf). Le verrou efface ARM puis RUN. La remontée de NRUN inhibe U8. Vérifier la durée réelle du signal de remise à zéro avec cette rétroaction.

Le [SN74LVC2G17DCKR](https://www.ti.com/lit/ds/symlink/sn74lvc2g17.pdf) remplace le SN74LVC1G07DBVR. La référence [JLCPCB C50714](https://jlcpcb.com/partdetail/C50714) figurait en stock au [relevé](catalogue.csv). Le rappel de 4,7 kΩ de la sortie du chien de garde disparaît, le réseau R13/R8 assure la polarisation. Bilan de 201 positions achetées et 62 codes, hors câbles, pack et module caméra. Vérifier à la commande le stock complet.

**Coût en veille.** La résistance interne de U8.3 vaut 32 à 100 kΩ selon ST. Sous 2,8 V, la seule commande NRUN peut donc consommer 28 à 87,5 µA, soit 0,67 à 2,10 mAh par jour. Ajouter la consommation de U8 et U9 et mesurer sur batterie. AON doit rester au-dessus de 2,7 V en surveillance, marge nominale de seulement 100 mV. Le budget d’autonomie reste à refaire.

## 2. Essais numériques

|Banc LTspice|Cas|Résultat et limite|
|---|---:|---|
|[Séquence](local.csv)|117|13 scénarios, trois coins du bouton et trois délais. Sans appui, aucune marche sur 9 essais USB. En régime normal, 9 maintiens. Aucun premier front, gel puis perte du fil donnent chacun 9 arrêts sur 9. Arrêt manuel dans 9 cas sur 9.|
|[Entrée](entree.csv)|72|Plateau haut au moins 387 mV au-dessus de 2 V et plateau bas au moins 227 mV sous 0,4 V. Front de 2 ns et décalage de masse jusqu’à ±200 mV.|
|[Ligne SAFE](safe.csv)|144|À 100 kΩ de fuite, 24 cas sur 24 passent. À 47 kΩ vers GND, 3 sur 12 ne garantissent plus 2 V. À 1 kΩ vers AON, les 12 cas dépassent le courant de caractérisation de 1,2 mA.|
|[Sortie VALID](canal.csv)|48|En fonctionnement nominal, les 8 demandes de coupure atteignent U3. Si VALID reste haute, 8 sur 8 sont masquées. Même résultat pour une coupure avec fuite positive imposée. L’entrée bloquée basse empêche le démarrage.|

[Lecture des résultats](bilan.py) et [synthèse](bilan.txt). Dans les lignes de séquence, les colonnes donnent le numéro de scénario, les démarrages précoces, les marches à 3,25 s, les arrêts stables en fin d’essai, les maintiens stables et les durées minimale et maximale en secondes. Les scénarios 3 et 6 imposent intentionnellement la même disparition de fronts à 4,2 s. Un premier front tardif coupe dans 3 cas sur 9. Les fronts parasites, NRUN bloqué haut ou la sortie de U8 ouverte empêchent tous les arrêts attendus. Le scénario 12 ne décrit que la première expiration sans réarmement périodique.

Les essais sont comportementaux. La séquence assimile les fronts utiles à des impulsions de remise à zéro et le second canal à une décision instantanée à mi-alimentation. Le banc SAFE mesure également la durée sous 0,8 V. Son verdict statique utilise 0,4 V. Le banc VALID étudie séparément l’hystérésis. Les seuils de travail 0,4 et 2 V encadrent les valeurs TI à 2,3 et 3 V, sans garantie distincte à 2,8 V. Les vérifications ne couvrent pas les états indéterminés de montée d’AON, les diodes de protection ou le comportement thermique réel.

## 3. Montage et contrôles

Les [contrôles](controle.txt) retrouvent les 157 broches précédentes avec une seule réaffectation, U3.1. Les 56 positions antérieures sont conservées. Les [ERC](erc.rpt), [DRC et parité](drc.rpt) passent. Le verrou 41 × 20 × 0,8 mm reste sur quatre couches. Le nouveau routage passe de 88 à 113 vias et de 554 à 646 mm de pistes. Surveiller le couplage depuis WDI, long de 36,85 mm sur le verrou, et vérifier les retours autour des vias des sondes. La nouvelle implantation ne valide pas les résultats thermiques antérieurs.

Conserver uniquement les six fils J5 → J1 du [lot 78](../78-faisceau/README.md) et les trois masses de ce groupe. Ne plus monter les touches 77. La liaison principale → verrou, dont le retour de masse est indispensable, reste distincte. Les deux longerons sont rétablis sans évidements et la grande ouverture inférieure est supprimée. Le nouveau passage latéral de WDI dans la cloison laisse un [trajet de 43,115 mm](passage.csv) de rayon minimal 2,1 mm sans intersection détectée à 0,44, 0,64 ou 0,84 mm. Les liaisons historiques principale → verrou restent à modéliser. Aucune tenue à la traction, aux vibrations ou à l’eau n’est démontrée.

**Essais suivants.** Sur mannequin et alimentation limitée, relever AON, NRUN, WDI, SAFE, VALID, ARM et EN. Couper J6 à plusieurs instants puis reconnecter le chargeur, bouton libre et maintenu. Vérifier le retour à l’arrêt sans réarmement. Injecter une demande thermique avec VALID figée haute et vérifier un second chemin de coupure avant toute clôture d’IN33. Refaire les essais d’humidité, de consommation et d’immunité IEC.

Rejouer les quatre .cir sous LTspice 26 puis lancer bash verifier.sh avec KiCad 9, pcbnew et Blender 5. Les journaux sont [local](local79.log), [entrée](entree79.log), [SAFE](safe79.log) et [VALID](canal79.log). Les scripts schema.py et cuivre.py reconstruisent le projet local à partir du lot 24 et des segments conservés. Le script de vérification ne remplace pas le circuit.
