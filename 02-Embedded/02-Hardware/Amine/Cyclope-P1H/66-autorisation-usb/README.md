# H66 · Autorisation USB et retour après surtension

**Décision.** Garder la protection d’entrée et refuser le simple changement de R17. La combinaison TUSB320LI, inverseur et TPS2553 à 68 kΩ est une variante d’étude. Elle maîtrise le courant établi dans les scénarios avec permission valide mais ne garantit ni la coupure sur défaut de commande ni la programmation par un PC avec pack épuisé. Elle n’est pas intégrée. Aucun changement de périmètre USB ni de la carte.

[Critères](exigences.md) · [États et banc de réception](interface.md) · [AMDEC](AMDEC.csv) · [Catalogue](catalogue.csv) · [Bilan économique](budget.csv)

## 1. Distinguer détection, limitation et protection

Le [témoin P1E lu avec KiCad](temoin.csv) raccorde USB5 à U2, puis VBUS au PMIC. Le [TPS259474L](https://www.ti.com/lit/ds/symlink/tps25947.pdf) est un disjoncteur à maintien du défaut. R3 de 2,55 kΩ donne un seuil nominal de 1,31 A. Ce composant ne règle pas le courant au droit USB. Le circuit historique a deux Rd de 5,1 kΩ sans lecture autonome de l’annonce.

Dans la fiche AXP2101 utilisée en [H38](../38-axp/README.md), le registre 16h après POR vaut 100 en binaire, soit une limite de 1,5 A. C’est une limite, pas une demande permanente. Le registre 15h indique 4,36 V pour VINDPM. Le courant de charge réel du registre 62h dépend du profil eFuse. Les limites de service VBUS sont 3,9 et 5,5 V. La valeur absolue de 12 V ne définit pas la tension de travail. Ne pas déduire une autorisation du seul branchement de VBUS.

## 2. Le pont OVLO ne couvre pas à lui seul la reprise à 5 V

[18 essais LTspice](seuils.csv) avec R16 et R18 de 10 kΩ, tolérances ±0,1 %, fuite de ±100 nA et seuils du §6.5 de la fiche TI. Pour P1E, R4 de 24,9 kΩ et R17 de 34,8 kΩ donnent les intervalles ci-dessous.

| Transition | Minimum | Maximum |
|---|---:|---:|
| Autorisation UV à la montée | 4,120 V | 4,277 V |
| Inhibition UV à la descente | 3,747 V | 3,903 V |
| Coupure OV à la montée | 5,288 V | 5,491 V |
| Réarmement OV à la descente | 4,810 V | 5,011 V |

Même avec des résistances idéales et sans fuite, le gain G = 1 + R17/R18 doit rester sous 5,5 / 1,223 = 4,497 pour garantir le seuil haut. Pour garantir le réarmement automatique lors d’une descente à 5 V, G doit dépasser 5 / 1,076 = 4,647. **Les intervalles sont disjoints.** Cette conclusion concerne le retour direct à 5 V après OVLO. Un débranchement complet suivi d’une nouvelle montée est un autre essai. La protection de P1E reste préférable à un relèvement dangereux de la limite. Le retour après coupure de câble et l’hystérésis d’une autre protection restent à vérifier.

## 3. Surtension sur un chemin déjà conducteur

Les [72 essais LTspice](surtension.csv) utilisent une rampe de 5 V vers 6, 9 ou 20 V, une durée de 0,1 à 100 µs, deux résistances de câble, 5 ou 12 µF en sortie et un délai de 0,5 ou 1,2 µs. L’interrupteur linéaire de 28,2 mΩ représente U2 passant. Le délai de 1,2 µs est typique selon TI. Le délai de 0,5 µs sert de sensibilité. Le modèle commande volontairement la coupure dès le seuil à la source avant câble avec ce délai. Il ignore la limitation du générateur et le déclenchement rapide en courant. La détection à la source peut donc anticiper la détection réelle. Sur ces scénarios, 21 dépassent 5,5 V et un dépasse 12 V. Les pics de ce modèle ne prédisent pas les dommages du produit.

Le [second calcul](dynamique.csv) suit le réseau RC au pas de 1 et 2 ns. En reproduisant le déclenchement anticipé, l’écart maximal avec LTspice est de 0,638 mV. En revenant à la broche d’entrée réelle du commutateur, le calcul ajoute un plafond de source et une ouverture rapide hypothétique 500 ns après franchissement de trois fois le courant nominal. Cette simplification ne modélise ni ITIMER ni l’intégralité des protections internes.

| Plafond de courant de la source | Cas au-dessus de 5,5 V sur 72 | Maximum simulé |
|---|---:|---:|
| 1,5 A | 60 | 5,783 V |
| 3 A | 60 | 6,104 V |
| Aucun | 52 | 11,454 V |

Le cas sans plafond peut provoquer plus tôt l’ouverture rapide sur surintensité. L’écart maximal en divisant le pas par deux atteint 12,86 mV. Le circuit d’essai omet le comportement de la TVS D5, C36, les inductances et les protections du PMIC. Les trois plafonds ne sont pas des annonces CC. Une limite de source n’est pas un substitut à la protection contre les surtensions. Ne pas appliquer ces tensions à la carte sur la base de cette étude.

## 4. Autoriser la charge avant démarrage

Le [TUSB320LI](https://www.ti.com/lit/ds/symlink/tusb320li.pdf), table 3 et §8.3.1, présente Rd sans batterie. PORT et EN_N vont à la masse, ADDR reste libre. Supprimer R1 et R2 uniquement dans cette variante. Avec une source par défaut, OUT1 est relâchée. Les annonces renforcées 1,5 A et 3 A tirent OUT1 au niveau bas. Une résistance de 909 kΩ ±1 % donne 899,91 à 918,09 kΩ pour VBUS_DET, dans la fenêtre publiée de 855 à 920 kΩ. Contrôler son raccordement sur USB5 même lorsque U2 coupe la logique. La broche et les sorties ne sont pas toutes tolérantes hors alimentation. Vérifier tout retour de courant (§7.3.3).

Alimenter la logique de détection depuis la sortie protégée U2, en amont du nouveau limiteur. Un [TLV75533P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) à 3,3 V évite d’imposer 5,25 V au TUSB320LI limité à 5 V de service. Il reste lui-même exposé aux transitoires passés par U2. Le rappel OUT1 doit suivre cette alimentation dont la rampe doit tenir dans 25 ms. La qualification CC de 168 ms indiquée par TI est distincte du temps de retrait de l’autorisation. Le [STUSB4500L](https://www.st.com/resource/en/datasheet/stusb4500l.pdf) donne deux sorties RP et une commande VBUS_EN_SNK. Sa sortie régulée 2,7 V est réservée au découplage. Son seuil haut par défaut de 5,75 V ne protège pas seul l’AXP. Le FUSB303TMX reste un candidat de catalogue sans preuve de commande autonome exploitable dans ce lot.

### Commande active et défaut

Les [20 calculs de commande](commande.csv) inversent OUT1 avec un [DTA114YETL](https://fscdn.rohm.com/en/products/databook/datasheet/discrete/transistor/digital/dta114yetl-e.pdf), rappel OUT1 et décharge EN de 10 kΩ. Le PNP est un modèle générique de gain 50 avec résistances internes aux deux coins, pas un modèle qualifié ROHM. Le drain de 250 Ω approxime le point 0,4 V à 1,6 mA. Les scénarios 0 à 4 imposent respectivement repos, permission normale, défaut bas au démarrage pendant environ 0,7 ms, parasite de 10 µs et sortie bloquée basse. Ces défauts sont des stimuli, pas des événements constatés sur TUSB320LI.

Sur impulsion de 10 µs, 100 nF directement sur EN laisse passer jusqu’à 1,814 V, au-dessus des 1,1 V de niveau haut du TPS2553. Les [30 essais filtrés](filtre.csv) ajoutent 10 kΩ en série et comparent les capacités effectives. La commande longue va de 2 à 15 ms. Contrôler EN bas sous 0,66 V et haut au-dessus de 1,1 V.

| C effective | Pic parasite de démarrage | EN minimal à 14 ms sous permission | EN maximal à 18 ms après retrait à 15 ms |
|---|---:|---:|---:|
| 220 nF | 0,6565 V | 1,568 V | 0,447 V |
| 470 nF | 0,3514 V | 1,558 V | 0,907 V |
| 1 µF | 0,1782 V | 1,424 V | 1,176 V |

Le condensateur de 220 nF n’a que 3,5 mV de marge avant dispersion réelle de capacité et température. Le modèle ne couvre que deux coins corrélés. Le plus grand condensateur retarde la révocation. Aucune valeur ne traite OUT1 bloqué bas. Ne pas adopter ce filtre comme protection unique. Ajouter au délai celui de coupure du limiteur, donné jusqu’à 3 ms au point de test TI.

### Courant disponible et suspension

Le [TPS2553DBVR](https://www.ti.com/lit/ds/symlink/tps2553.pdf), §8.5.1, avec 68 kΩ ±1 %, donne environ 343 à 439 mA par les équations TI. Les [48 essais](accord.csv) supposent la sortie de U2 déjà établie, une rampe idéale, 1,5 mA auxiliaires, une résistance de passage de 180 mΩ et un VINDPM simplifié qui réduit la demande totale sur 80 mV sans délai. L’AXP réel réduit d’abord la charge puis peut solliciter la batterie. La demande de 320 ou 500 mA est celle de l’ensemble en aval. Elle ne programme aucun registre.

Avec la permission, le maximum atteint 440,94 mA et les pertes série jusqu’à 341 mW. La suspension d’essai à 6 ms a un budget de 2,5 mA selon les repères [H03](../03-courant/README.md). En l’absence de droit ou après retrait à 5 ms, les 24 cas restent au budget auxiliaire imposé. Les 24 cas de retrait à 8 ms ou de permission bloquée échouent à 6 ms. Les 12 derniers restent en défaut à 8,5 ms. Après retrait à 5 ms, le PMIC peut encore voir plus de 4 V à 8,5 ms dans le modèle sans décharge rapide. Ne pas déduire le détachement du seul rail aval.

La variante TPS2553DBVR-1 verrouille un défaut prolongé et risque de couper la charge si la limitation persiste. La variante sans suffixe peut se réessayer après défaut thermique. Aucune n’est qualifiée ici. Sur PC, un accord réel de 500 mA doit précéder l’autorisation et rester valide. La branche de permission PC, la validation ROM sur pack vide, la charge autonome sur adaptateur sans annonce renforcée et le retrait sur suspension sont encore ouverts. Le délai de 6 ms est un repère de simulation, sans valeur normative. L’appel initial de C36, le budget de capacité et la suspension réelle nécessitent les essais de l’[interface](interface.md).

## 5. Coût et reproduction

Le [delta](delta.csv) ajoute douze poses et retire deux Rd pour la détection et la limitation seules. La projection passe de 114 poses et 48 codes à 124 et 53. Le [budget](budget.csv) sans filtre augmente de 0,8045 à 1,4930 USD hors montage. Avec filtre, 126 poses. Il manque la commande PC et toute correction des écarts. Le relevé du catalogue n’est pas une réservation. Les solutions restent à comparer à une commande intégrée plus compacte.

Depuis ce dossier, générer filtreH66.cir avec `python3 filtre.py`, exécuter les cinq fichiers CIR en mode batch LTspice 26.2.1, puis lancer `python3 -B controle.py`, `python3 -B dynamique.py` et `python3 -B temoins.py` avec pcbnew. Les journaux sont conservés sans chemins locaux. Les cinq bancs représentent 188 cas LTspice. Les 216 calculs RC complémentaires ne sont pas comptés comme simulations LTspice. Aucun ERC ou DRC produit nouveau, le schéma et le routage demeurent inchangés.
