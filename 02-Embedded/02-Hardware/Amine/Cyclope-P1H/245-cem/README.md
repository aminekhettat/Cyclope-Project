# H245 · Comparaison CEM sur copies de H227

[H246](../246-v33/README.md) complète les résultats par banque avec le couplage V33. Le gain de C22 se confirme sur les 18 fronts rapides et disparaît dans trois cas lents.

**Essais de conception uniquement. Fabrication bloquée.** [H227](../227-sda/Liaisons/Cyclope.kicad_pro) reste la référence. Comparer à charges identiques évite de confondre réduction du courant et amélioration du routage.

## V1 · Deux condensateurs rapprochés, nomenclature constante

[Carte remplie](V1.kicad_pcb) et [rapport KiCad](test-reports/V1/reference.json). C7 se rapproche de U3 sans déplacer L1. C18 se rapproche de J2. Le premier essai de repérage de C7 touchait le marquage de U3. Le [rapport pilote](test-reports/pilote/C7.json) est conservé. Après repositionnement du texte, 96 violations projet, zéro ouverture, zéro écart de parité et zéro ERC. Aucun seuil modifié.

| Boucle | Aller + retour H227 → V1 en mm | Aire vectorielle en mm² | L de branche en nH | L de banque en nH |
|---|---:|---:|---:|---:|
| Entrée C7 | 7,258 → 6,553 | 5,557 → 4,840 | 5,106 → 4,612 | 5,326 → 4,869 |
| Cœur C18 | 26,353 → 26,145 | 24,925 → 24,876 | 17,641 → 17,539 | 12,829 → 12,789 |

[Aire](Geometrie.csv) calculée par la norme de la demi-somme des produits vectoriels des sommets successifs des chemins fermés H233. Les portions opposées peuvent se compenser. Les chemins de retour du plan restent des approximations. La réduction sur C18 est trop faible pour conclure compte tenu du choix du retour et des dix transitions qui subsistent.

[Calcul résistif](Comparaison.csv) avec matrices H232, remplissage recalculé et 200 ms de capture avec émission à 70 °C. VSYS gagne 0,351 mV en J et 0,346 mV en P. Le gain moyen des réseaux est de 0,017 et 0,016 mW. LX reste à 4,937 mΩ. La dégradation calculée de 0,022 µV sur IO et DVDD est sous la résolution utile du maillage. La garde caméra [H236](../236-marge-io/README.md) reste ouverte.

## Modèle de comparaison

Exécuter suite.sh dans un dossier de travail isolé par jetable.py, puis python3 cpu.py spectre python3 spectre.py. Le script reprend les matrices mutuelles de H233, impose le courant total et propage exactement le système linéaire par exponentielle matricielle sur 200 intervalles par front. Les 56 pics de contrôle avec mutuelles sur H227 et V1 concordent à moins de 0,000001 mV avec les résultats H233 et leur rejeu. L’énergie ESR est intégrée pendant le front seul.

[Impulsions](Impulsions.csv) et [spectres](Spectre.csv) couvrent 25, 50 et 100 % de capacité effective, ESR de 5, 20 ou 50 mΩ et ESL de 0,25, 0,5 ou 1 nH, un facteur à la fois autour de 20 mΩ et 0,5 nH. Ces scénarios remplacent provisoirement les courbes de polarisation, de température et de dispersion manquantes. La grille de 4 501 fréquences de 10 kHz à 300 MHz sert à détecter les antirésonances. Zpic désigne le plus élevé des maxima locaux intérieurs. Zéro indique leur absence. L’impédance est celle des branches parallèles couplées vues au port de charge. Les modèles ignorent la réponse active, la nappe, les effets distribués et les couplages entre banques. Les pics constituent des essais de sensibilité, sans valeur de mesure CEM ni de prédiction absolue à la broche.

## V2 · Essai de six substitutions, sans pièce supplémentaire

[Projet V1](V1/Cyclope.kicad_pro) · [BOM V1](test-reports/V1/BOM.csv) · [Projet V2](V2/Cyclope.kicad_pro) · [BOM V2](test-reports/V2/BOM.csv)

Dans V2, C7, C8, C17, C18, C19 et C22 passent de 100 nF CL05B104KO5NNNC C1525 à 1 µF CL05A105KA5NQNC C52923 déjà référencé en 0402. Les deux nomenclatures ont été recoupées avec les champs des 166 symboles montés ou réservés. La présence d’un code catalogue ne confirme ni le stock ni la courbe de polarisation. C161 reste inchangé, la réduction à 0,5 ns serait de seulement 0,20 mV sur 352 mV.

### Décision par fonction

[Pics calculés](Verdict.csv) en mV pour les fronts rapide puis lent, 50 % de capacité, ESR 20 mΩ et ESL 0,5 nH. Le budget de chaque banque est un critère d’étude interne.

| Port, fronts en ns | H227 | V1 | V2 | Budget mV |
|---|---:|---:|---:|---:|
| Entrée U3, 5 et 50 | 717,81 / 133,92 | 660,08 / 137,16 | 643,04 / 87,06 | 50 |
| Sortie U3, 5 et 50 | 310,69 / 48,82 | 310,69 / 48,82 | 308,37 / 36,05 | 50 |
| Cœur J2, 10 et 100 | 133,43 / 42,17 | 133,05 / 42,22 | 129,49 / 19,15 | 5 |
| Analogique, 10 et 100 | 22,35 / 8,81 | 22,35 / 8,81 | 20,67 / 4,62 | 5 |
| IO, 10 et 100 | 122,22 / 21,29 | 122,22 / 21,29 | 121,36 / 15,76 | 5 |
| Radio, 100 et 1 000 | 55,53 / 33,17 | 55,53 / 33,17 | 31,09 / 31,36 | 50 |
| Alimentation XCLK, 0,5 et 5 | 352,39 / 38,14 | 352,39 / 38,14 | 352,39 / 38,14 | 5 |

Chaque substitution réduit les deux pics dans les 15 cas appariés par front face à V1. La dispersion est corrélée entre les composants. La conclusion ne couvre pas une dégradation spécifique du 1 µF. La perte ESR d’entrée à 5 ns augmente de 8,21 à 8,76 pJ entre H227 et V2. La perte radio à 100 ns baisse de 19,03 à 17,45 pJ. Les chutes résistives statiques sont identiques sur V1 et V2 à charge égale.

C7 abaisse l’antirésonance calculée de V1 de 1,57 Ω à 10,51 MHz vers 0,184 Ω à 3,24 MHz. À 24 MHz, son impédance passe de 0,637 à 0,727 Ω. C22 offre le meilleur gain radio des trois positions essayées. L’impédance à 24 MHz augmente de 1,168 à 1,195 Ω. Vérifier en priorité C22 sur banc, en mesurant simultanément V33 au WROOM et à U3 avec la même charge. C8 et C22 partagent V33 et ont été modélisés à deux ports distincts sans leur couplage réciproque. Aucun de ces résultats ne qualifie la boucle complète.

### Caméra et extinction

Le [rejeu modal H236](Camera.csv) inclut nappe, retour commun et activité à 24 MHz. Sans TX et à 50 %, C19 réduit le déficit IO de 4,223 à 4,127 mV en J et de 1,877 à 1,783 mV en P. La marge logique J se dégrade de −1,190 à −1,212 mV. La moyenne IO bouge de moins de 0,01 µV entre V1 et V2 en J. Corriger la chute série et le retour reste prioritaire.

[Essais RC et rampe imposée](Sequence.csv) selon les scénarios H171. Avec 1 µF externe, sans injection et 240 Ω sur DVDD ou 300 Ω sur les autres rails, le délai vers 90 mV passe de 1,443 à 2,061 ms sur DVDD, de 2,184 à 3,120 ms sur AVDD et de 2,704 à 3,640 ms sur DOVDD. Une injection de 300 µA sous 300 Ω suffit à rendre le seuil inaccessible. La charge supplémentaire de 0,9 µF par rail demanderait 14,18 mA de plus sur DVDD et 25,96 mA par rail 2,8 V pour une montée linéaire en 100 µs, dix fois plus en 10 µs. Les pentes et courants limités réels restent inconnus. Écarter les trois changements caméra. Maintenir l’interdiction de réarmement sur minuterie seule.

### Filtrage différentiel et stabilité

La [fiche TPS63802 de TI](https://www.ti.com/lit/ds/symlink/tps63802.pdf#page=5) indique au moins 4 µF effectifs en entrée et 7 µF en sortie à 3,3 V. À 25 %, les seules banques locales offrent arithmétiquement 5,025 et 16,525 µF sur H227 et V1, 5,25 et 16,75 µF sur V2. Les distances vers C6, C10 et C11 limitent leur contribution à haute fréquence. Mesurer les capacités effectives sous polarisation et vérifier les recommandations de placement des sections 10.2.2.3 et 10.2.2.4.

[Étude source](Source.csv) avec résistance de boucle VSYS et masse à chaud, 5 à 50 nH hypothétiques en série, amont idéal, banque d’entrée couplée. H est le transfert du bruit de source à l’entrée U3 à vide. Le critère de sensibilité de 1 à 100 kHz compare le maximum de l’impédance de source chargée par la banque au module de la résistance incrémentale d’une charge à puissance constante prise à 3 V et 0,676 A. À 20 nH, J et 50 %, V2 donne 2,23 % et −14,24 dB à 24 MHz. Une inductance série hypothétique de 100 nH et 50 mΩ donne 3,39 % et −28,27 dB, au prix de 33,79 mV au pic et 14,15 mW efficaces. Écarter cet ajout. Le rapport calculé ignore l’impédance dynamique AXP, les couplages de masse et la commande du TPS. La stabilité reste ouverte. Relever les impédances complexes amont et entrée puis les réponses aux échelons dans les deux sens de conversion et à la transition, avec les charges radio et caméra simultanées.

### Retours et mode commun

[Audit KiCad](Audit.csv) et [projections](Retours.csv). Les trois cartes partagent les mêmes signaux et le plan In1 d’un seul tenant. Les longueurs D+ et D− totalisent respectivement 39,751 et 39,982 mm avec deux et quatre vias. Hors projection In1, on trouve 1,776 et 3,162 mm. Cette vue verticale ignore le plan immédiatement voisin des segments B.Cu. Le contrôle par couche [H163](../163-usb/README.md) reste nécessaire. MCLK et A_PCLK mesurent 20,800 et 12,511 mm avec deux vias chacun. Aucun gain de timing revendiqué.

J1 relie son blindage à GND. Le courant de mode commun peut circuler par le câble, le plan et les capacités vers le corps et la plaque. La nappe J2 partage ses retours avec les signaux asymétriques. [Étude modale USB](Modes.csv) d’une impédance série hypothétique de 0,2 Ω + jωL entre terminaisons égales. À 100 MHz, 100 nH en mode commun donnent de −10,37 à −0,19 dB selon la terminaison de 10 à 150 Ω. En différentiel, 20 nH de fuite sous 90 Ω donnent −0,031 dB et un temps de montée propre de 0,244 ns. Le modèle ignore la conversion entre modes, la saturation et les capacités parasites. Aucun filtre ajouté. Mesurer le courant commun sur câble complet, les deux orientations du connecteur, l’œil USB et les retours de nappe avec et sans plaque isolée, puis comparer à fronts identiques. Maintenir D1 et D2.

### Contrôles et décision

| Copie | ERC | Ouverts / parité | DRC projet | Druid JLCPCB | Druid PCBWay |
|---|---:|---:|---:|---:|---:|
| [H227](../238-druid/test-reports/H227/Profils.csv) | 0 | 0 / 0 | 96 | 966 | 732 |
| [V1](test-reports/V1/Profils.csv) | 0 | 0 / 0 | 96 | 966 | 732 |
| [V2](test-reports/V2/Profils.csv) | 0 | 0 / 0 | 96 | 966 | 732 |

Les compteurs KiCad plafonnent plusieurs catégories à 199. Voir [H243](../243-plafonds/README.md). Les profils sont éprouvés séparément sans relâcher les règles projet. Les 318 vias et la zone RF restent inchangés. Le remplissage V1 est repris à l’identique sur V2 après substitution des seules propriétés. Les deux copies ont les mêmes pastilles, pistes, vias et surfaces de cuivre vérifiées. Rejouer après spectre.py les scripts copies.py, audit245.py, camera.py, filtres.py et verdict.py, chacun sous cpu.py avec un libellé distinct et jetable.py. Les études de cette révision sont numériques, sans modèle actif constructeur ni mesure physique.

**Conserver H227.** Les deux copies restent des témoins. C22 est la première substitution à vérifier. Exiger zéro ERC, zéro DRC projet et fabricant applicable, zéro ouverture et zéro écart de parité avant fabrication, puis lever les autres réserves [H231](../231-decision/README.md).
