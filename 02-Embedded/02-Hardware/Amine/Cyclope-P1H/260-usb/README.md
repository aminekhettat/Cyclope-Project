# H260 · USB-C, trajets utiles et conversion entre modes

**Conserver les protections D1 et D2 et les résistances série. Aucune self ajoutée.** Le modèle montre que l’atténuation en mode commun pur peut coexister avec une hausse du bruit commun créé par le signal différentiel. La priorité est de qualifier le retour sous les deux lignes, en particulier D+ sur B.Cu, et les transitions de couches. H227, V1 et V2 donnent les mêmes résultats pour ces indicateurs.

## 1. Deux sens d’insertion

Le [guide USB d’Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html) vise une paire parallèle à longueurs égales, 90 Ω différentiels ±10 %, une référence continue, des transitions minimales et deux vias de retour à chaque transition. Le cumul de toutes les pistes USB_DP et USB_DM de H245 inclut les branches vers D1 et D2 et le second contact du connecteur. La différence de 0,231 mm entre cumuls ne caractérise pas le trajet de données.

| Contact → WROOM | Longueur estimée | Dont verticale | Vias | Hors projection locale, halos retirés |
|---|---:|---:|---:|---:|
| A6 → U4.14 | 38,262 mm | 1,260 mm | 3 | 22,330 mm |
| A7 → U4.13 | 43,695 mm | 3,260 mm | 5 | 6,602 mm |
| B6 → U4.14 | 35,622 mm | 1,260 mm | 3 | 21,658 mm |
| B7 → U4.13 | 42,835 mm | 3,260 mm | 5 | 6,669 mm |

Les [trajets](Trajets.csv) sont les plus courts sur le [graphe](Graphe.csv) des axes du cuivre. Les [étapes](Etapes.csv) relient les extrémités de piste dans chaque empreinte à son centre de pastille. Les résistances R19 et R20 sont des éléments localisés sans longueur de corps. Traversées suivant les hauteurs H233, avec seulement 0,13 mm parcouru lors d’une transition B.Cu vers In2. L’axe de pastille est une convention géométrique. En particulier, A6 rejoint le réseau par B6. Les contacts et les boîtiers demandent une extraction électromagnétique pour connaître le retard exact. D− dépasse D+ de 5,433 mm côté A et de 7,213 mm côté B.

Les [axes KiCad](Axes.csv) proviennent de copies temporaires des [trois cartes](Sources.csv) avec leurs zones enregistrées. La projection compare F.Cu et In2 à In1 GND et B.Cu à In2 V33, hors disques de rayon 0,352 mm autour des vias du signal comme en [H163](../163-usb/README.md). La part hors plan est répartie au prorata lors du découpage d’un segment. Un défaut de projection indique un retour à examiner. Même lorsque V33 couvre une piste, le retour vers GND dépend du découplage.

Les [distances aux deux premiers vias GND](Retours.csv) atteignent 2,624 et 2,700 mm près de DP en (89,0 mm, 82,4 mm). Sur USB_DM en (115,8 mm, 73,3 mm), elles valent 0,570 et 3,926 mm. Il faut vérifier qu’ils ferment effectivement la boucle. Aucun rayon d’acceptation inventé. La [branche vers D1](Derivations.csv) mesure environ 5,43 mm contre 1,72 ou 2,31 mm vers D2. Mesurer la tension résiduelle aux deux entrées du WROOM avant de conclure sur l’ESD.

## 2. Conversion électrique à 100 MHz

Cas de comparaison à 45 Ω par conducteur en mode commun. Les chiffres expriment la variation en dB de la tension au connecteur avec la self par rapport à la carte initiale, pour une excitation du WROOM de même amplitude. Une valeur positive indique une augmentation. La fréquence sert au diagnostic CEM.

| Hypothèse de ligne | Sens | Différentiel transmis | Commun créé par le différentiel | Commun transmis |
|---|---|---:|---:|---:|
| 45 Ω uniforme | A | −0,025 | −1,129 | −1,724 |
| 45 Ω uniforme | B | −0,024 | −1,475 | −1,716 |
| Retour dégradé | A | −0,044 | +3,693 | −1,837 |
| Retour dégradé | B | −0,042 | +2,465 | −1,828 |

Le [modèle nodal](modes.py) conserve le second contact non branché et les dérivations. R19 et R20 valent 22 Ω. Le pilote de 23 Ω par branche est hypothétique. Chaque segment est une ligne sans pertes à 6 ps/mm. La seconde hypothèse interpole de 45 à 75 Ω par conducteur selon la fraction hors projection. Cette loi sert à tester la sensibilité, elle ne déduit pas l’impédance réelle du PCB. Les vias utilisent 0,8 nH/mm traversé, 3 mΩ et 0,25 pF plus 0,1 pF/mm de fût inutilisé. Chaque contact ajoute 0,5 pF. Les [TPD1E05U06DPY, page 7](https://www.ti.com/lit/ds/symlink/tpd1e05u06.pdf#page=7) sont ramenées à 0,42 pF à 2,5 V et 1 MHz avec une inductance de retour supposée de 1 nH. Cette représentation petit signal ne simule aucun écrêtage ESD.

La self fictive est en série avec R19 et R20 sans modifier les pistes. Chaque enroulement de 55 nH a 45 nH de mutuelle, 0,2 Ω et 0,5 pF en parallèle sur la branche série. Cela donne 10 nH différentiels et 100 nH communs par conducteur. La position, le boîtier et la disponibilité ne sont pas validés. Les [192 lignes de réponse](Conversion.csv) et [96 comparaisons](Insertion.csv) distinguent émission et réception entre 6 MHz et 1 GHz. Les colonnes CD relatives comparent la sortie commune à la sortie différentielle pour une excitation différentielle. Les deltas d’insertion comparent les amplitudes absolues à excitation identique. Ce sont des transferts de tension sur terminaisons modales. Les pertes réelles du câble, son blindage, les couplages mutuels entre pistes et le retour par le corps restent à mesurer.

Le [banc LTspice](Paire.cir) rejoue les huit configurations en émission à 100 MHz sous 45 Ω. Les [16 mesures](Paire.txt) recoupent les calculs à [moins de 0,000001 dB](Verification.csv). Il s’agit d’une vérification numérique du même modèle. Aucune validation d’œil USB, d’immunité IEC, d’énumération sur carte vierge ou de conformité à 90 Ω. Comparer les deux sens au réflectomètre puis mesurer le courant commun sur le câble et l’œil avant tout arbitrage de filtre. Les règles KiCad restent inchangées.

## Reproduction

Sous jetable.py à priorité basse, utiliser `python3 cpu.py kicad /usr/bin/python3 extraire.py`, puis `python3 cpu.py nom python3 script.py` pour chemins.py, modes.py et paire.py. Exécuter `python3 lancer.py` pour LTspice puis `python3 cpu.py controle python3 verifier.py`. Le lanceur protège le journal existant.
