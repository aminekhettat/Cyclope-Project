# H157 · Alimentation de la caméra avant autorisation vidéo

La base reste [H156 Angle](../156-distribution/Angle/Cyclope.kicad_pro), commit b6ee286. Aucun changement de schéma, de routage, de tension programmée ou de nomenclature. Ne pas alimenter le module. Le sens de la nappe et la polarité du cœur restent à vérifier selon [H117](../117-module/README.md).

## Ce que mesure le WROOM

Sur le [câblage hérité](../154-chgled/connexions.csv), GPIO2 via R35/R37 et GPIO3 via R36/R26 suivent AL1 et AL2 avant U151 et U152. Chaque pont de deux résistances de 10 kΩ divise par deux. Les trois mesures de sortie exigent une instrumentation sur TP14, TP15 et TP16. Le point de test ne prouve pas la tension après la nappe. Vérifier également au module par rapport à sa masse. Ne pas confondre GPIO14/21 du SCCB avec GPIO47/48 du bus AXP.

## Banc LTspice

[Résultats](Rails.csv), [circuit](banc.cir), [lanceur](lancer.py), [contre-calcul](lecture.py). Le [capteur OV3660, tableau 8-3 et figure 2-6](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) donne en cœur externe et IO à 2,8 V des courants de travail de 6 mA en IO, 28 mA en analogique et 64 mA au cœur. Ce ne sont pas des maxima garantis. Le banc ajoute 18 mA de charges locales IO selon le scénario H156. Le seuil 2,70 V est la cible système du projet, plus restrictive que le minimum capteur de 1,71 V. Vérifier indépendamment les seuils de la logique et du module acheté.

Le modèle TI TLV75515P TRANS est contrôlé par empreinte. Les pentes des TPS22917 à 1 nF sont idéalisées à partir de [H98](../98-commutateurs/sequence.csv). Le modèle n’inclut ni dispersion complète du LDO, ni couplage des GPIO, ni retour réel des interrupteurs, ni saturation du power path AXP. La décharge de 150 Ω est une hypothèse. La source ALDO est imposée stable. Les chutes résistives reprennent [les ports extraits](../156-distribution/Convergence.csv), avec retour numérique commun dans la nappe. Les résistances GND sur carte restent des approximations par port. Les deux premiers essais avec avertissement de nœud flottant sont [écartés](ecartes/banc.cir). Le banc corrigé charge AV par une sonde de 10 MΩ et allonge la décharge.

| Cas | IO en charge | Analogique | Cœur min | ADC IO |
|---|---:|---:|---:|---:|
| [2,8 V, cuivre 20 °C, boucle 80 mΩ](nominal.txt) | 2,788 V | 2,784 V | 1,481 V | 1,398 V |
| [2,716 V, cuivre 70 °C, boucle 294,2 mΩ](limite.txt) | 2,695 V | 2,692 V | 1,464 V | 1,356 V |
| [Même coin, boucle 94,1 mΩ](courte.txt) | 2,703 V | 2,692 V | 1,477 V | 1,356 V |
| [U151 ouvert, consigne nominale](ouvert.txt) | zéro au mieux | voir journal | voir journal | 1,400 V |

Dans les deux cas chauds, les ADC IO simulés coïncident malgré une différence de 7,60 mV au module. Seulement 2,92 mV de réserve dans le meilleur de ces deux cas. À 1 % sur les résistances, le rapport du pont varie de 0,495 à 0,505, soit ±14 mV pour 2,8 V, avant erreur ADC. Une validation amont seule accepte potentiellement une sortie absente. La chute négative de 2,56 mV dans l’essai ouvert vient du retour commun au cœur. Cette injection de défaut force volontairement les autres rails sur des charges fictives.

Les commandes de banc à 1, 7 et 13 ms remplacent le calendrier 1/4/6 ms de [H156](../156-distribution/Camera.csv). Les seuils de montée sont franchis vers 4,99 / 10,92 / 13,39 ms au coin bas. La charge de 14 à 15 ms est électronique, sans lancement du capteur. Les coupures sont demandées à 16, 18 et 20 ms, avec moins de 4 mV résiduels au bout de 1,99 ms sur ce modèle. Ces horaires ne constituent pas une autorisation de commander en boucle ouverte.

Reproduction depuis ce dossier dans jetable.py avec `python3 lancer.py`, puis `python3 cpu.py lecture python3 lecture.py`. Le lanceur vérifie le journal de H156 et conserve les cas déjà terminés. Le [journal CPU](ChargeCPU.csv) enregistre les fenêtres de cinq secondes, les admissions à un cœur, les suspensions et les reprises.

## Séquence proposée sur banc instrumenté

[Adaptateur C++17](rails.hpp) et [33 essais synthétiques](Sequence.csv) via `bash verifier.sh` dans jetable.py. Il ne pilote pas de carte réelle. Il appelle les interfaces de [démarrage H113](../113-temporisation/depart.hpp) et [coupure H105](../105-autorisation-video/coupure.hpp). L’implémentation des mesures et des sorties physiques reste à fournir. Aucun retour aval fictif ne doit être remplacé par la consigne AXP.

1. Un nouvel ordre explicite en repos impose l’isolation, XCLK arrêté, RESETB bas, PWDN haut dès que IO est disponible, sorties vidéo inhibées et drains SCCB relâchés. Relever SYS et AL1/AL2 déjà régulés. Les trois tensions en aval doivent être inférieures à 100 mV, erreur comprise. Le mode surveillance exige une mesure récente et valide.
2. Confirmer l’amont pendant 500 µs. Demander IO par GPIO39, puis AV par GPIO40 et enfin le cœur par GPIO41. Les deux premiers intervalles font au moins 6 ms. Chaque rail doit franchir sa fenêtre avant 5 ms et y rester. La fenêtre IO du projet est de 2,70 à 3,00 V, AV de 2,60 à 3,00 V et cœur de 1,425 à 1,575 V. Les erreurs instrumentales sont déduites des deux côtés. Arrêter en cas de régression. Le délai de franchissement testé est un critère de banc plus strict que le seul temps de montée.
3. Après 5 ms de cœur stable, appeler H113 une seule fois. La figure 2-6 et la section 2.4.2 de la [fiche OV3660](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) demandent une attente avant la libération de PWDN, puis au moins 1 ms avant RESETB haut, au moins 2 ms de XCLK et 20 ms après RESETB haut avant de configurer par SCCB. Préserver la préparation, les 32 ms de ARM38 bas et la confirmation de H113. L’interface de banc doit vérifier les événements individuellement et surveiller les tensions pendant cet appel bloquant. La durée totale seule ne suffit pas.
4. Appeler la surveillance même si les lectures s’arrêtent. Un trou supérieur à 250 µs ou une mesure invalide force l’arrêt. Cette cadence ne protège pas de surtensions brèves. En arrêt normal, interdire la capture, terminer la trame et libérer le bus. Couper ensuite selon H105, avec inhibition physique, arrêt XCLK et décharge contrôlée cœur, AV puis IO. En défaut, sauter l’attente de trame et poursuivre la coupure même en cas d’erreur. Le défaut reste mémorisé dans l’instance sans réarmement automatique.

[Tests](tests.cpp) sur hôte, mesures synthétiques toutes les 100 µs avec erreur supposée de 5 mV. Cas 0 en vidéo puis chute du cœur, 1 à 3 rail manquant, 4 chute IO, 5 SYS bas, 6 à 8 sonde ou temps invalide, 9 démarrage prématuré, 10 surtension avec incertitude, 11 marge IO insuffisante, 12 autorisation périmée, 13 perte de flux, 14 arrêt normal, 15 décharge non confirmée, 16 seuil atteint trop tard. Les seize dernières lignes injectent un échec à chaque étape H113. Codes de défaut selon l’énumération Erreur de rails.hpp. Un blocage du processeur, la conservation en mémoire non volatile et les délais physiques ne sont pas couverts par ces tests.
