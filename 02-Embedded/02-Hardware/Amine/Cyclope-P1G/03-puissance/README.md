# 03 · Diminuer les pertes entre le pack et la carte

**Étude de routage uniquement.** Ouvrir [KiCad/P1A.kicad_pro](KiCad/P1A.kicad_pro). Le nom technique reste celui de la hiérarchie P1E. Cette copie reprend le schéma historique avec son AXP et les trois sorties caméra encore dangereuses. Elle ne contient pas la future logique de sécurité. Ni fabrication ni mise sous tension avec le capteur.

## Résultat

À 1,2 A imposé sur BAT, le renfort BAT6 réduit la chute estimée de **147 à 70 mV** à 20 °C. Le gain de 93 mW est instantané pour ce courant, sans préjuger de la consommation moyenne ni de la température. La sélection exige une amélioration sur BAT sans augmenter la chute du 3,3 V par rapport au témoin.

|Variante KiCad|BAT à 1,2 A|V33 à 858 mA|USB5 à 1,307 A|Décision|
|---|---:|---:|---:|---|
|P1E témoin|147,2 mV|63,7 mV|34,6 mV|Garder intacte|
|P1G-C, élargissements après étape 02|147,2 mV|59,8 mV|26,8 mV|Bénéfice sur les étranglements|
|BAT6, renfort de rayon 0,6 mm|69,7 mV|60,2 mV|26,8 mV|Meilleur compromis des trois essais|
|BAT12, rayon 1,2 mm|53,8 mV|65,9 mV|26,8 mV|Écartée car elle pénalise le 3,3 V|

Les résultats détaillés sont dans [chutes.csv](chutes.csv). Le passage voisin de TP7 et TP11 est repris en déplaçant deux sommets de V33 de 0,15 mm par axe. Les segments de 0,13 mm de V33 et USB5 ont disparu. Le minimum global sur ces réseaux est maintenant de 0,16 mm. Les [21 changements de largeur](modifications.csv) sont relevés après translation des sommets. Le renfort sur In2.Cu suit BAT avec priorité sur le remplissage V33. Le plan de masse In1.Cu est conservé. Aucune modification du module ESP32-S3, du contour ou des positions d’interface.

## Comment lire les essais

La relation R = ρ × longueur / (largeur × épaisseur) s’applique à une piste rectiligne. Additionner les résistances de toutes les branches d’un réseau surestime le trajet utile. Ici, on résout les potentiels d’un maillage de cuivre sous un volt entre deux ports. La résistance est l’inverse du courant total. La chute utilise R × I et les pertes R × I². Sur BAT, J3.1 injecte le courant et U1.33 le collecte. Les autres cas utilisent les ports déclarés dans reseau.py.

- Conductivité du cuivre représentée par ρ = 1,724 × 10⁻⁸ Ω·m à 20 °C. Hypothèses de 35 µm externes, 17,5 µm internes, paroi de via 20 µm, trajet F.Cu vers In2.Cu de 0,9 mm puis 0,1 mm vers B.Cu. Confirmer le [stackup JLCPCB quatre couches](https://jlcpcb.com/features/4-layer-pcb) avant tout calcul d’impédance.
- Les mailles de 40 et 25 µm vérifient la sensibilité numérique. La forme exacte des pastilles est approchée par leur rectangle englobant. Les sorties de même référence sont considérées équipotentielles. Le modèle ne comprend pas les contacts, le retour de masse, les pertes AC ou l’échauffement couplé. Les 2,713 A sur LX sont une pointe, pas un courant efficace.
- Pour illustrer le rôle des zones, [sans-zones.csv](sans-zones.csv) montre la première approximation sur les deux premières cartes. Exemple sur P1E, V33 passe de 100,9 à 74,3 mΩ quand le remplissage est inclus. Seul chutes.csv inclut le cuivre des zones.
- [LTspice](pointes.cir) rejoue 24 cas, quatre géométries, deux températures de cuivre imposées et trois tensions de batterie. Les trois branches du banc sont indépendantes. La source 3,167621 V imposée est le creux du [modèle TPS63802 antérieur](../01-validation/Bancs/Replay/Charge.log). Les capacités, le pack à 220 mΩ, le transistor à 60 mΩ et le disjoncteur à 28 mΩ sont des hypothèses. Le banc ne simule ni la loi du PMIC, ni les appels radio réels.
- Cas sévère BAT6, batterie à vide de 3,2 V et cuivre à 70 °C. L’entrée du convertisseur descend à 2,757 V, et la branche indépendante du module descend à 3,096 V. Les 96 mV résiduels au-dessus de 3,0 V doivent encore couvrir les dispersions et le retour. Voir [pointes.csv](pointes.csv). Une température de cuivre imposée ne démontre aucune limite de contact.
- Un premier élargissement de VBUS a laissé 0,48 mm au bord au lieu des 0,50 mm projet. Le [rapport de rejet](rejet-bord.rpt) explique pourquoi le générateur impose une réserve au contour. Les variantes corrigées ont zéro violation DRC, zéro pastille isolée et zéro divergence schéma-carte. Les dix erreurs ERC historiques restent ouvertes. Le [DRC final](verification-drc.rpt) et l’[ERC](verification-erc.rpt) ont été relancés sur la copie livrée.

## Reproduire et décider

Recréer la variante C du dossier 02. Depuis ce dossier, avec les mêmes dépendances, exécuter les commandes suivantes. Le générateur travaille sur des copies et ne remplace pas le projet KiCad livré.

```sh
python3 elargir.py
python3 batterie.py
OPENBLAS_NUM_THREADS=1 python3 reseau.py
python3 pointes.py
# Simuler pointes.cir avec LTspice en mode batch
python3 pointes.py extraire
```

Pour V1, V2, V5 et V7, mesurer en quatre fils la chute J3.1 vers BAT et U3 vers U4 sur charge fictive, avec retour et état du pack instrumentés. Contrôler température et bruit. Rechercher une implantation rapprochant la borne pack du gestionnaire, puis recommencer sur le schéma sécurisé. La paire USB reste à revoir selon les [recommandations Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html), notamment impédance différentielle et référence continue. Les contraintes de [fabrication JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/) ne garantissent pas la tenue thermique des pistes.
