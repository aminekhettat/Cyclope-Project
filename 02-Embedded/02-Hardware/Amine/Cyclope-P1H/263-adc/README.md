# H263 · Ce que les deux entrées analogiques peuvent autoriser

**Garder AL1 à 2,8 V et réserver la copie Mesure aux essais.** Changer les ponts améliore le comportement au reset sans modifier le cuivre. Le contrôle amont ne garantit toujours pas la tension au capteur, même avec une lecture exacte. Fabrication et mise sous tension restent bloquées.

## Consigne et démarrage

Le [bilan des 24 phases actives](Consigne.csv) reprend [H261](../261-bilan/Marges.csv) pour H227 à 70 °C. Pour maintenir 2,705 V au module, le modèle demande au plus 2,76283 V en sortie AL1, arrondis à 2,763 V pour le calcul de présélection. Ce maximum se produit dans l’essai de charge active à 1 A de plafond USB. Il ne constitue pas une autorisation de tirer 1 A. Le calcul conserve les courants de chaque phase, sans rétroaction sur leur valeur.

- À 2,8 V avec ±3 % supposés, la borne basse vaut 2,716 V. La garantir à 2,763 V demanderait de limiter la dispersion négative à 1,32 % environ, avant toute marge dynamique supplémentaire.
- À 2,9 V dans la même hypothèse, il resterait 13 mV contre le plafond de travail de 3 V. [H64](../64-masses-nappe/README.md) dépassait ce plafond de 14,96 mV avec une ancienne géométrie. Ce précédent motive un contrôle de dépassement sur H227. Il ne prédit pas son amplitude sur cette carte.
- À 3,32 V de cellule et 140 mΩ, en pointe sans USB en J, le modèle limite AL1 à 2,618 V après 300 mV de perte de régulation, pour un besoin de 2,761 V. SYS manque aussi de 244 mV. Aucune augmentation de consigne ne résout ce cas. Vérifier la tension disponible sous charge avant la capture et caractériser l’arrêt de la caméra en cas de creux.

## Mesure et configuration de GPIO3

Le [guide Espressif](https://documentation.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html) impose de tenir les ADC hors de la bande intermédiaire de 1,4 à 2 V pendant les 5 premières ms à partir de CHIP_PU à 75 % de VDD. La [lecture de configuration](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html#strapping-pins) a son propre délai de 3 ms. Pour GPIO3, on applique également le critère bas général de 0,25 × VDD de la [fiche S3, page 65](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf#page=65), soit 750 mV à 3 V. Le rôle JTAG dépend du profil eFuse. Un niveau indéterminé ne démontre pas à lui seul un échec du boot.

| Diviseurs haut / bas | GPIO3 maximum au repos, J à 2,884 V | Marge face à 750 mV | Courant nominal des deux ponts sous 2,8 V |
|---|---:|---:|---:|
| H227, 10 / 10 kΩ à 1 % | 1 456,38 mV | −706,38 mV | 280 µA |
| H165, 24,9 / 10 kΩ à 0,1 % | 827,52 mV | −77,52 mV | 160,46 µA |
| Mesure, 34,8 / 10 kΩ à 0,1 % | 644,74 mV | +105,26 mV | 125 µA |

Ces [bornes](Bornes.csv) concernent les rails maintenus pendant un redémarrage, en régime établi. Le gain de 155 µA concerne les deux rails actifs. Ne pas le compter en veille rails coupés. La copie reprend C852732 de R17 pour R35 et R36, C190095 de R16 pour R37 et R26. Le nom R17 dans les tableaux désigne cette combinaison. Les [quatre remplacements](BOM.csv) conservent 135 pièces CMS sous 50 codes, les empreintes 0402 et les 30 points de test. Vérifier disponibilité, dérive et coût avant sélection.

## Pourquoi conserver un contrôle en aval

Les prises de tension ne sont pas au même endroit sur les deux lignes. En J au point de 100 mA, la prise IO perd environ 7,29 mV contre 24,56 mV à l’entrée U151. La [reconstruction par le rapport nominal](Erreur.csv) peut donc surestimer cette entrée de 45,87 mV sur H227 et 21,31 mV sur Mesure, avant erreur ADC. La charge absorbée par le pont est incluse. La prise AV est plus proche électriquement de U152. Mesurer aussi la sortie de chaque interrupteur, le cœur et les masses de la nappe. Une voie ouverte en aval reste indétectable par ces seuls ponts.

Avec une erreur totale hypothétique de ±6 mV au GPIO et la copie Mesure, la [présélection à vide](Presel.csv) pour AL1 entre 2,763 et 2,884 V donne 624 à 636 mV. Or à 2,800 V, des lectures de 619 à 631 mV sont possibles. Des refus injustifiés sont donc possibles. Sur la grille entière explorée, toutes les [lectures nominales](Nominal.csv) ne passent que jusqu’à ±3 mV pour Mesure et ±4 mV pour H165. H227 échoue déjà avec les seules tolérances de résistances. Le premier calcul supposait à tort un ensemble non vide pour H227. Le contrôle corrigé traite ce cas explicitement.

La [fiche S3, tableau 5-6](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf#page=66) donne ±5 mV à ATTEN0 après calibration jusqu’à 850 mV dans ses conditions d’essai, à 25 °C avec 100 nF, entrée continue et Wi-Fi coupé. La copie ne comporte aucun condensateur sur ces ADC. Les ±6 mV intègrent ici 1 mV supplémentaire pour l’arrondi. Cette hypothèse ne garantit pas la précision réelle. Qualifier en priorité l’acquisition avec 7,77 kΩ de résistance de Thévenin, le bruit radio et les transitoires GPIO3 au reset. Tester aussi le cas du WROOM hors alimentation avec ALDO maintenu, hors modèle.

## Preuves et limites

Les [576 calculs](Points.csv) couvrent les deux scénarios de cuivre H232, trois charges à batterie de 3,70 V, trois rapports et quatre tensions imposées. Les quatre signes haut et bas sont communs aux deux diviseurs. La source commune imposée évite de confondre dispersion et perte de régulation. Les matrices incluent les retours du WROOM et des deux pieds de pont. L’ajout de la surface équipotentielle de R35 [modifie](Ecarts.csv) la résistance calculée de AL1 de −0,879 mΩ à 20 °C. Ce changement de modèle ne représente aucun gain de routage.

Les [72 contrôles LTspice](Verification.csv) vérifient les deux extrêmes de 2,716 et 2,884 V au rapport maximal par réseau linéaire équivalent. Écart absolu inférieur à 0,057 µV. Le [banc](Prises.cir) vérifie le calcul des potentiels avec couplage des retours. Il ne modélise ni l’échantillonneur ni les protections internes ni la dynamique de l’AXP.

La [copie KiCad](Mesure/Cyclope.kicad_pro) conserve les mêmes objets en violation sur chacun des trois profils. [ERC](test-reports/ERC.json) à zéro, aucune connexion restante, aucune différence de parité. [Projet](test-reports/Projet.json) 96 violations, [JLCPCB](test-reports/JLCPCB.json) 966 et [PCBWay](test-reports/PCBWay.json) 732. Les seuils restent inchangés.

Reproduire sous environnement jetable à priorité basse, sans Blender. Les extractions existantes et le journal LTspice sont réutilisés. Le [journal CPU](ChargeCPU.csv) enregistre les admissions.

```bash
bash suite.sh
python3 cpu.py transfert python3 lecture.py
python3 lancer.py
python3 cpu.py seuils python3 verifier.py
bash kicad.sh
python3 cpu.py final python3 verifier.py
```
