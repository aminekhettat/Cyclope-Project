# H67 · Présence USB et autorisation côté ESP32-S3

**Décision en revue.** Conserver l’USB natif et la limitation indépendante de [H66](../66-autorisation-usb/README.md). Écarter l’intégration du détecteur étudié tant que la capacité réellement couplée, la marge de consommation et les délais restent inconnus. La projection KiCad sert à chiffrer cette option. Le schéma produit reste inchangé.

[Exigences](exigences.md) · [Schéma d’étude](Presence.pdf) · [AMDEC](AMDEC.csv) · [Références](nomenclature.csv) · [Stocks consultés](catalogue.csv)

## F9 et F18 · Distinguer les deux contrôleurs

L’[audit local](audit.csv) de CYCLOPE_GEN3_ESP32CAMSW au commit 756007d9 trouve Arduino-ESP32 4.0.0, les premiers choix hwcdc et CDCOnBoot désactivé et aucune initialisation TinyUSB dans le fichier principal. Vérifier les options effectivement compilées. Le [contrôleur Serial/JTAG](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/usb-serial-jtag-console.html) permet la maintenance. Le [relevé OpenOCD](https://raw.githubusercontent.com/espressif/openocd-esp32/master/doc/usb_adapters/esp_usb_jtag/303a_1001_esp_usb_jtag.txt) décrit un périphérique 303a:1001 déclaré autoalimenté, MaxPower 500 mA. Cet exemple ne prouve ni le descripteur du lot prévu ni la configuration acceptée par le PC.

Réserver GPIO19 et GPIO20 pour D− et D+. Vérifier séparément ROM vierge, Serial/JTAG et application USB-OTG sur le PHY partagé. Sans accord vérifiable, conserver la charge PC inhibée. Aucun ESP correspondant détecté lors de la lecture locale. L’amorçage sur pack épuisé reste à démontrer.

## F1 · Détection pour l’option USB-OTG autoalimentée

Le [guide ESP-USB](https://docs.espressif.com/projects/esp-usb/en/latest/esp32s3/usb_device.html) conduit à éprouver 4,35 et 4,75 V ainsi que la retombée en 3 ms au retrait. Deux solutions économes ne permettent pas de garantir cette fenêtre dans les hypothèses étudiées.

- Un pont direct devrait transmettre au moins 54,7 % à la montée et au plus 17,8 % à la descente pour VIH = 0,75 VDD, VIL = 0,25 VDD et VDD compris entre 3,094 et 3,465 V.
- Avec [PGTH de U2](https://www.ti.com/lit/ds/symlink/tps25947.pdf), le rapport VBUS/PGTH devrait atteindre 4,35/1,076 = 4,04 et rester sous 4,75/1,223 = 3,88.

Pour le [TPS3808G01](https://www.ti.com/lit/ds/symlink/tps3808.pdf), les bancs LTspice modélisent le seuil 405 mV ±2 %, une hystérésis haute de 3 % et la fuite ±25 nA. Résistances de précision à ±0,1 % puis ±0,325 % en sens opposés, avec dérive hypothétique de 50 ppm/K sur 45 K. Ajustement à ±2 %. Ce sont des modèles de sensibilité. La sortie réelle et les rampes lentes restent à mesurer.

| Banc | Résultat dans la fenêtre | Conclusion |
|---|---:|---|
| [Rapport haut/bas de 10](seuil.csv) | 28/32 | Retombée possible à 4,338 V |
| [Rapport corrigé](ajuste.csv) | 32/32 | À 20 V imposés, la résistance de 4,99 kΩ dissiperait 65,5 mW |
| [Deux résistances de 2,49 kΩ puis 43 Ω et pied de 499 Ω](partage.csv) | 16/16 | 4,3656 à 4,7372 V. À 20 V, 32,7 mW par 2,49 kΩ au nominal |

La sollicitation à 20 V porte sur le pont seul. Vérifier tension admissible, déclassement et transitoires sur chaque broche avant essai matériel.

### Retrait du câble

Le modèle maintient U2 conducteur à 45 mΩ entre les 264 nF du port et la capacité aval. Les ponts de 34,9 et 44,8 kΩ restent présents. Deux critères simultanés sont utilisés pour trier les cas. SENSE doit passer sous 95 % du seuil à 2,98 ms et le courant modélisé avant retrait rester sous 2,5 mA. Les 20 µs réservées ne garantissent pas la commutation sur rampe lente. Le courant exclut plusieurs consommateurs de la carte.

| Variante | Aval 0 µF | 1 µF | 2 µF | 12 µF |
|---|---:|---:|---:|---:|
| [Initiale](retrait.csv) | 12/24 | — | 8/24 | 1/24 |
| [Ponts ajustés](decharge.csv) | — | 20/24 | 17/24 | 0/24 |
| [Pont partagé](partageRC.csv) | — | 12/12 | 12/12 | 0/12 |

[Contrôle indépendant](bilan.csv) sur douze cas sans charge du pont partagé. En ramenant les trois chemins de décharge en parallèle, la constante de temps vaut R équivalente × (264 nF + capacité aval). La limite aval la plus basse calculée est 2,1914 µF sur les coins sélectionnés. Écart maximal à 3 ms avec LTspice de 0,072 mV. Le pont consomme déjà 0,996 mA à 5,5 V. Ajouter cette valeur aux 1,5 mA auxiliaires hypothétiques de H66 laisserait environ 4 µA. Refaire le bilan complet sans double comptage. Mesurer le découplage réel par U2, le délai de sortie, les fuites sous V33 absent, la remontée avec CT ouvert et les retraits rapides. Conserver les capacités requises pour la stabilité et la protection.

## F7 · Autorisation PC de référence

[Code C](usb_budget.c) à intégrer et instrumenter côté ESP uniquement après affectation des entrées et de la coupure physique. Initialiser à zéro, sérialiser les événements, horodater leur génération à la source et appeler la mise à jour à chaque perte de condition. Une suspension impose une reprise puis une nouvelle validation. Un défaut persiste jusqu’à réinitialisation délibérée. SOF et présence VBUS seuls ne donnent aucun droit. La voie PC reste inhibée en veille, en ROM et en Serial/JTAG. Traiter séparément la charge autonome Type-C. Une file logicielle retardée peut masquer une révocation transitoire. Prévoir une inhibition asynchrone et mesurer sa latence.

[Tests](tests.txt) sur hôte avec UBSan, 10 752 combinaisons dont une autorisée, dix événements, neuf pertes et débordement. Le courant de 442 mA est un stimulus. Compilation croisée de l’objet Xtensa réussie, sans exécution cible.

## Intégration et répétition

Sept poses, six codes catalogue, 0,6133 à 1,0556 USD indicatifs hors assemblage et TP31 provisoire. [Huit repères imprimés](serigraphie.csv), sans noms de signaux. [ERC](erc.rpt) et parité à zéro, [DRC](drc.rpt) et [variante à 0,20 mm](drc-020.rpt) sans violation géométrique. Les douze connexions ouvertes de la projection quatre couches de 42 × 19 mm expliquent le code 5. Aucune validation de routage ou de disponibilité de place sur le produit.

Relancer les six fichiers .cir en mode batch LTspice 26.2.1 ou exploiter les journaux fournis avec les commandes suivantes. Le test croisé demande xtensa-esp32s3-elf-gcc dans le PATH. Le lecteur Linux retourne 2 en absence de cible.

~~~sh
python3 controle.py
python3 bilan.py
python3 -B verifier.py
bash test.sh
python3 lire_usb.py
~~~
