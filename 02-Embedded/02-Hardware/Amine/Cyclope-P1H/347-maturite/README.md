# Cyclope Gen3 · H347 · Décision de maturité du 2 janvier 2027

**Conserver H333 comme référence numérique JLCPCB. Fabrication du prototype, mise sous tension et production bloquées.** Le premier risque à traiter est la perte du retour de régulation 3,3 V. Un contrôle logiciel du WROOM arrive trop tard si son propre rail devient dangereux.

[Projet KiCad](../333-angle/Correction/Cyclope.kicad_pro) · [Carte](../333-angle/Correction/Cyclope.kicad_pcb) · [BOM](../338-ensemble/BOM.csv) · [AMDEC prioritaire](AMDEC.csv) · [Témoin H227](../227-sda/Liaisons/Cyclope.kicad_pro)

## Révision contrôlée

Branche BG_WORK, dessin H333 au commit local **a9319c7**. H334 à H346 documentent les résultats sur cette carte inchangée. Aucun envoi, achat, lancement de fabrication ou essai sous tension. Le SHA-256 du PCB vaut `670fa682713199bfbe135e81fd806331648118345fcc93c8c890535fec83eff4`.

| Contrôle KiCad 9.0.8 | H227 | H333 |
|---|---:|---:|
| [ERC sur 11 feuilles](../333-angle/test-reports/ERC.json) | 0 | 0 |
| [DRC projet](../333-angle/test-reports/Projet.json) | 96 | 0 |
| [DRC JLCPCB](../333-angle/test-reports/JLCPCB.json) | 966 | 0 |
| Liaisons ouvertes et écarts de parité | 0 | 0 |
| [PCBWay informatif](../333-angle/test-reports/PCBWay.json) | 732 | 131 |

Le [bilan par famille](../333-angle/Jalon-JLCPCB.md) distingue les compteurs plafonnés. Les contrôles sont indépendants sur zones remplies. Les 29 largeurs, 45 isolements et 22 écarts au bord sont corrigés sans exclusion ni relâchement. Les 318 vias restent percés à 0,20 mm avec 223 diamètres de 0,50 et 95 de 0,45 mm. In1 conserve une seule composante de masse. Les 131 écarts PCBWay comprennent 95 anneaux et 36 distances entre trous.

La monocarte avec ESP32-S3-WROOM et AXP2101 conserve le contour 51,5 × 19,55 mm avec décrochement local à 20,45 mm. Quatre couches, 1 mm, cuivre cible 1 oz externe et 0,5 oz interne. Le [recoupement des capacités JLCPCB](../320-usb/Fabricabilite.md) complète le profil Druid 1.2.0. Confirmer l’empilage exact, les épaisseurs finies, le perçage, le masque et le cumul des tolérances. Sur U4.41 la réserve nominale au-dessus de 0,30 mm n’est que de 0,5 µm. Un DRC positif ne garantit pas cette réserve en série.

## Avant d’autoriser un prototype

1. **Sécuriser le 3,3 V et le cœur caméra.** Sur [27 défauts de via](../337-coupures/README.md), l’ouverture en (109,949 mm, 77,089 mm) isole R9.1 tout en laissant U4 relié. Sur copie, étudier une prise de contre-réaction indépendante de cette métallisation. Rejouer les ruptures du pont lui-même et du retour de masse. Démontrer une limitation sûre même si le logiciel ne démarre pas. Couvrir aussi le court-circuit de U153 vers DVDD.
2. **Reprendre le budget caméra.** Les [trajets aller et retour à chaud](../334-cuivre/README.md) donnent 2,6978 V sur DOVDD au plateau, soit −7,2 mV face à 2,705 V. La pointe simultanée évaluée en statique descend à −44,65 mV de marge. Le [calcul RC avec ACK](../336-camera/README.md) manque de 4,16 mV. AL1 seul atteint 245 mΩ pour un budget de 243 mΩ incluant U151 dans ce scénario. Vérifier la résistance de chaque contact et la charge réelle avant substitution. Contrôler aussi les étranglements BAT, USB5 et VBUS et le déficit VSYS de 23,74 mV à 3,32 V à vide.
3. **Conditionner la séquence à la tension aval.** Les [quatre essais LTspice](../339-sequence/README.md) montrent au centre IO, AV puis cœur à 4,934, 10,861 et 13,390 ms. Avec U151 ouvert, l’ADC amont reste à environ 1,4 V malgré un aval absent. Dans le cas bas, AV met 2,109 ms à descendre sous 95 mV. Exiger une preuve de présence et de décharge aval, y compris au reset. Les rampes imposées et le modèle constructeur du LDO ne valident pas le profil usine AXP.
4. **Lever les risques de raccordement et de charge.** Le [tableau des 24 contacts](../346-protections/Orientation.csv) concorde avec le témoin en ordre inversé. Le sens opposé change 22 fonctions, dont GND et DVDD. Contrôler le module et la nappe réels hors tension. Vérifier le pack protégé 1S, le détrompage J3, la sonde, les seuils usine, le courant USB autorisé avant logiciel et la limitation thermique. Le [balayage USB 5 V sans PD](../346-protections/README.md) ne garantit ni la garde de 5,5 V ni la reprise à 5 V après surtension.
5. **Résoudre l’intégration avant de figer les achats.** Le [scénario mécanique X5.5](../338-ensemble/README.md) de 105,5 × 30 × 17 mm excède la coque demandée de 5,5 × 1 × 1 mm. Il reste soumis à arbitrage. Avec kit compact, 43,239 g nominaux pour un pack de 22 g, jusqu’à 51,603 g avec 23 g et 55,603 g avec 27 g. Même sans kit, la borne à 23 g atteint 50,381 g. Viser un pack garanti à 21,397 g maximum ou une coque de 9,832 g maximum dans les hypothèses du calcul, puis peser chaque poste avec tolérances. Le plafond de 50 g tout compris demeure impératif.

## Mesures physiques à prévoir après levée des risques et autorisation

| Domaine | Résultat calculé | Validation attendue |
|---|---|---|
| [Démarrage et supervision](../344-supervision/README.md) | 54 cas de ligne, marge basse de 26,18 mV au WROOM. Le régime PWM ne couvre pas les premiers cycles. | Mesurer VSYS, V33, EN et reset au démarrage, batterie faible, rebond USB et bouton coincé. Vérifier veille profonde, absence de mise en marche sur USB, arrêt forcé et réarmement après relâchement. |
| [Boucles](../335-boucles/README.md) et [couplage](../340-horloge/README.md) | À front identique, estimation à J2 de 25,68 à 48,99 mV crête à crête de H227 à H333. | Mesurer simultanément U161 et J2 avec retour local, puis entrée et sortie U3 en charge radio. Aucun filtre supplémentaire retenu sur cette seule sensibilité. |
| [Vidéo et SCCB](../342-video/README.md) | À PCLK 24 MHz, un cas à −85 ps. Six franchissements invalides par fréquence. | Commencer à PCLK 10 MHz avec XCLK distinct à 24 MHz. Vérifier onze voies, niveaux, temps de préparation et maintien, fronts et retours hors tension sur la nappe réelle. |
| [USB](../341-usb/README.md) et [ESD](../346-protections/README.md) | Écarts de parcours de 5,796 et 7,576 mm selon orientation. C36 précède la limitation active. | Tester les deux sens, programmation à vide, débogage, appel initial, retours, court-circuit et décharges IEC sur produit assemblé. |
| [Thermique et autonomie](../345-contact/README.md) | À 35 °C et cinq images/s, point chaud 41,06 °C pour 37,35 °C de travail. Déficit de dissipation 165 mW. | Corréler peau, cellule, PMIC et module avec contact dégradé. Vérifier la charge seule et deux heures d’usage sur pack vieilli. À 80 % de capacité utile, il manque 122 mAh en émission soutenue avec 1 600 mAh nominaux. |
| [Montage](../338-ensemble/README.md) | J2 et J3 au dos, 3,50 mm entre verrou ouvert et guide. Réserve de nappe 0,018 mm avant tolérances. Reprojection des volumes H121 uniquement. | Valider en CAO complète et sur maquette le montage sans dépose, la pince PA11 réversible sans vision ni outil, les trois touches, l’USB bas, l’antenne, les vibrations et l’étanchéité. |

## Conditions de série et traçabilité

La nomenclature réunit 166 repères dont 135 CMS avec 51 codes montés, 30 points de test et R33 non montée. Passifs normalisés relevés de 0402 à 0805. La disponibilité, la pose double face, la lisibilité après montage et le préassemblage laissant seulement caméra et batterie à monter localement restent à confirmer. La réduction de nomenclature reste incomplète. Aucun lot de série avant validation de la configuration exacte, qualification des essais, clôture documentée de l’AMDEC complète et décision du propriétaire.

Les [15 risques prioritaires](AMDEC.csv) complètent les analyses antérieures. Chaque nouvelle modification impose de reprendre les calculs concernés, le remplissage, ERC, DRC, parité, ouvertures et preuves sur la même révision. Les [37 injections locales](../343-preuves/README.md) vérifient la détection et la reprise des contrôles de fichiers. Le pipeline distant n’a pas été exécuté. Les anciens bancs H175, H236, H256 et H271 sont hors du verdict H333.

[Inventaire et empreintes](Rapports.csv) · [Contrôles CPU](CPU.csv) · [Résultat](Verification.txt). Rejouer sous environnement jetable avec `python3 cpu.py verifier python3 verifier.py`. Le vérificateur contrôle la cohérence du dossier, y compris les résultats défavorables.
