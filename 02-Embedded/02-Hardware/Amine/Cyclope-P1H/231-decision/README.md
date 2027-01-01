# Cyclope Gen3 · H231 · Décision de conception

**Conserver [H227 Liaisons](../227-sda/Liaisons/Cyclope.kicad_pro) et instruire en priorité le procédé JLCPCB. Gel et fabrication refusés à ce stade.** Aucun changement de composant, de piste ou de schéma. L’ESP32-S3-WROOM-1-N16R8, l’AXP2101 et le TPS63802 restent les références. Origine du bilan électrique [H228](../228-bilan/README.md).

## Décision actualisée après H232 et H233

**Courant au pire cas non garanti.** La [synthèse par trajet](../232-courant/Synthese.csv) associe aux deux procédés les 27 chemins, leurs marges conditionnelles, incertitudes et mesures. Les [hypothèses de cuivre réduit](../232-courant/README.md) ne constituent pas des minima contractuels. L’[étude des boucles](../233-boucles/README.md) distingue la conduction et les transitoires. Les valeurs d’inductance sont des estimations géométriques.

1. Obtenir les bornes de section finie aux passages BAT et VSYS et la métallisation minimale des trous avant de retenir un courant admissible. Sur l’hypothèse J, treize trajets sortent de la plage de l’abaque, sept dépassent le filtre stationnaire à +10 K, cinq gardent une réserve conditionnelle et deux ne sont évalués qu’en impulsion. Les essais de contrainte comprennent des états déjà incompatibles avec les tensions requises.
2. En charge active à 1 A de port supposé autorisé, le scénario à 320 mA de charge impose 424 mA efficaces sur USB5 et VBUS. Ne pas programmer la limite théorique de 148 mA obtenue à réserve thermique nulle. Confirmer la charge autonome avant firmware, les courants de terminaison et la température. Aucune charge active portée sur soi validée.
3. Vérifier la tension au capteur et les fronts de courant réels avant toute optimisation locale. Dans le scénario agrégé de capture à chaud, l’hypothèse J descend à 2,6977 V sur IO. La marge calculée dépend de la charge des traducteurs et de la nappe. L’estimation de boucle couplée à l’entrée U3 passe de 2,83 à 5,33 nH quand on tient compte des trajets communs. Ne pas ajouter directement les excursions des bancs isolés.
4. Subordonner la correction du contour et des marquages à la vérification des jeux. Le [contrôle de masque](../230-fabricabilite/Masque.csv) identifie 73 textes à moins de 0,15 mm d’une ouverture avant agrandissement.

## Décisions par ordre de priorité

| Sujet | Ce que les preuves permettent de décider | Condition pour avancer |
|---|---|---|
| Fabrication | [H230](../230-fabricabilite/README.md) classe les 96 écarts. Aucun sous les minima numériques JLCPCB retenus. PCBWay avec 35 µm internes place 34 jeux sous 5 mil et ajoute 0,216 g. | Confirmer coupe 1 mm, compensation, métallisation minimale, trous U4 et fentes locales. Vérifier R0,50 en coque puis définir le rayon dans le dessin. Corriger la sérigraphie au gel, sans perdre de repère. |
| Caméra | [LTspice H229](../229-coincidence/Pause.txt) donne 2,703815 V pendant une pause radio, soit 1,185 mV sous la garde. [H206](../206-batterie/README.md) échoue en émission sur SYS à 3,32 V et 140 mΩ dans les 72 cas. | Mesurer IO au module et AL1 simultanément, avec capture, radio, acquittement et batterie basse. Préserver la garde. Aucune compensation par l’ordonnancement seul. |
| Nappe | Les [24 contacts](../175-nappe/Correspondance.csv) correspondent sous hypothèse inversée. [H221](../221-commutation/README.md) borne U151 à chaud entre 124 et 125 mΩ au passage de la garde pour 20/20 mΩ, entre 83 et 84 mΩ pour 10/30 mΩ. | Avant toute alimentation, établir la référence du module et la continuité selon [H117](../117-module/README.md), confirmer faces, broche 1 et les cinq branches de résistance séparément. Recalculer avec dispersion selon [H177](../177-reception/README.md). |
| Protection du cœur | [H195](../195-delai/README.md) donne 42,74 ns dans un cas limite de court-circuit de U153. Les ADC amont peuvent ignorer une coupure aval. | Arbitrer la confirmation aval des trois rails et la protection indépendante. Obtenir la tenue tension-durée constructeur. Ne pas attribuer cette protection au logiciel. |
| Séquence | L’arrêt en 2 ms n’est pas garanti. [H171](../171-decharge/README.md) chiffre 2,704 ms pour une hypothèse de décharge. [H216](../216-bilan/README.md) conserve les alertes sur données périmées, blocage et reset. | Contrôler IO puis AV puis DV à la montée et l’ordre inverse à la descente. Mesurer aussi la perte simultanée de ESP_EN et l’isolation hors tension. Refuser un réarmement sur retour de tension ou USB seul. |
| Entrée et charge | Conserver U2 et D5 comme hypothèses de banc. Les [essais H82](../82-entree/essais.csv) et le [profil usine H84](../84-vbus-axp/README.md) demeurent ouverts. | Vérifier 5 V sans PD, coupure vers 6 V, courant autorisé, appel, retour, court-circuit, retrait, veille, fin et reprise de charge, bouton coincé et carte vierge. Qualifier les décharges sur produit fini selon [IEC 61000-4-2:2025](https://webstore.iec.ch/en/publication/68954). Les fronts simulés ne valent pas essai IEC. |
| Cuivre | 318 vias contre 319, dont 68 GND et 28 V33. Le gain de 0,313 % concerne USB_DP. Les [27 trajets](../223-led/Trajets.csv) restent applicables. | Aucun retrait supplémentaire justifié. Contrôler le retour USB, l’antenne, les transitoires du TPS63802, les tolérances des sections et les points chauds avant validation. |

## Budget thermique et masse

Le [calcul](budgets.py) interpole séparément la façade, le point local et la face peau entre 25 et 35 °C, puis retient le premier dépassement. Le réseau thermique linéaire [H156](../156-distribution/boitier.py) suppose les puissances constantes durant deux heures et un contact peau à 34 °C. Les [128 limites](Thermique.csv) sont des estimations issues de H156, sans recalage sur prototype H227. Aucune extrapolation au-delà des deux températures. Les critères de [H78](../78-autonomie/README.md) sont exploratoires.

- Capture et émission nominales, contact ajusté. La cible de surface de 37,35 °C est atteinte vers 30,76 °C ambiants et celle de 35,56 °C vers 28,69 °C. À 35 °C ambiants, point local à 41,03 °C et cellule à 40,14 °C.
- Charge active, port de 0,5 A à 25 °C. Le point local atteint 38,44 °C. À 35 °C, il atteint 47,10 °C et la cellule 46,31 °C. Ne pas valider le port sur soi en charge. Qualifier les seuils NTC du pack et les températures en coque, puis vérifier deux heures de service avec images utiles.
- La lame d’air de 0,35 mm simulée déplace la chaleur. En capture à 35 °C, le maximum de surface passe à 40,13 °C et la cellule à 40,39 °C. Aucun retrait du diffuseur ni crédit de masse sur cette base.

Le [budget de masse](Masse.csv) reprend les neuf enveloppes [H164](../164-diodes/Masse.csv), l’ajout de cuivre du voyant et une borne haute pour SDA. Le cas haut totalise 55,561 g. À enveloppe hors pack inchangée, il reste **21,439 g au maximum pour le pack**. Même avec un pack à 23 g, il faut encore récupérer 1,561 g. Un pack à 27 g impose un gain de 5,561 g. L’option cuivre interne 35 µm réduit encore le budget pack à 21,223 g. Maintenir les protections, la sonde, la pince, la caméra, le câblage, les joints et l’interface thermique dans la pesée. Aucune garantie qu’un pack de 1 200 à 1 600 mAh respecte ce plafond.

L’[ancienne maquette X5.5](../81-prise/README.md) à 105,5 × 30 × 17 mm dépasse l’enveloppe 100 × 29 × 16 mm de 5,5 × 1 × 1 mm. Ses jeux ne prouvent pas ceux de la coque imposée. L’intégration demeure bloquée, notamment sur l’accès tactile à J2/J3 et la zone du décrochement. Aucun travail Blender pendant les simulations.

## Dossier de reprise

Le [registre](Registre.csv) consolide 229 observations historiques ouvertes dont 121 F3, avec recouvrements entre variantes. Les priorités d’arbitrage portent sur la surveillance aval et la tenue du cœur. Les données fournisseur et pesées manquent avant de pouvoir statuer sur la nappe et le plafond de masse. Ne pas lancer une nouvelle série de variantes sans élément discriminant.

Sous jetable.py à priorité basse, utiliser `python3 cpu.py budgets python3 budgets.py`, `python3 cpu.py registre python3 registre.py` puis `python3 cpu.py controle python3 controle.py`. [Journal CPU](ChargeCPU.csv). Le calcul [Masse H175](../175-nappe/README.md) n’a pas finalisé son journal à la rédaction. Conserver ses traces et ne pas l’interrompre sans l’autorisation demandée.
