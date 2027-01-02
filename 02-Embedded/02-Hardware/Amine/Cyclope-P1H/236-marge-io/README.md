# H236 · Budget de tension à la caméra

**Aucune garantie de 2,705 V à l’entrée IO sur H227.** Les calculs RC à 24 MHz rejouent les contacts et les signaux de [H229](../229-coincidence/README.md) avec les matrices à section réduite de [H232](../232-courant/README.md). La limite de 2,705 V inclut une garde interne de 5 mV. Les valeurs suivantes ne sont pas des mesures. Les deux bancs LTspice ont été préparés pour vérification indépendante. Le premier calcul était encore actif lors de ce bilan.

| Hypothèse à 70 °C | Marge IO sans TX | Marge IO en TX | Marge logique sans TX | IO sans TX avec interrupteur idéal |
|---|---:|---:|---:|---:|
| Cuivre historique | −1,186 mV | −1,057 mV | +1,617 mV | Non recalculée |
| J | −4,223 mV | −4,003 mV | −1,190 mV | −0,107 mV |
| P | −1,877 mV | −1,776 mV | +1,161 mV | +2,240 mV |

Le [bilan continu](Chutes.csv) à 3,70 V et 140 mΩ, sans TX et avec acquittement, impose 23,60 mA sur AL1. En J, la piste AL1 perd 5,82 mV, U151 4,13 mV, la piste DOVDD 1,75 mV, la masse commune 0,70 mV et la nappe 2,53 mV dont 2,23 mV au retour. Ces contributions dépassent déjà les 11 mV disponibles en partant de 2,716 V. La [simulation RC](Essais.csv) ajoute les fronts et le demi-découplage. La limite sans TX à 2,700 V ne garde que 0,777 mV avant dispersion supplémentaire du régulateur, du câblage et des contacts. Le point haut de H232 emploie d’autres courants. Ne pas additionner ces résultats.

Les [croisements à 1 mΩ près](Seuils.csv) montrent, avec 20 mΩ par branche à 25 °C, un budget total AL1 et U151 de 242 à 243 mΩ pour J et de 244 à 245 mΩ pour P. La piste seule atteint 246,65 mΩ dans J. À 10 mΩ par branche, la borne basse du budget de U151 remonte à 48,35 mΩ dans J et 148,21 mΩ dans P. Les seuils ne laissent aucune réserve. Une charge idéale de 0 mΩ est un test de sensibilité. Conserver les protections et l’isolation tant que les résistances de la nappe et de U151 au point réel ne sont pas garanties.

## Reproduction

Sous jetable.py à priorité basse, utiliser `python3 cpu.py bilan python3 marge.py`, puis `python3 cpu.py seuils python3 seuils.py` et `python3 cpu.py banc python3 banc.py`. Le premier essai s’est arrêté sur la garde logique de H174. Le solveur point.py restitue sa valeur négative et contrôle l’équilibre, la marge SYS, le WROOM et l’entrée de l’ALDO. Les quatre points de référence reproduisent les états H174 et les minima dynamiques H229. Les pas de 1/12 et 1/24 ns concordent à moins de 1 µV. Les hypothèses de résistance de U151 restent celles de [H221](../221-commutation/README.md).

[Capture J](CaptureJ.cir) et [Capture P](CaptureP.cir) représentent le cas sans TX à 175 mΩ et 20 mΩ par branche. Les températures sont intégrées aux résistances. Le modèle ne simule ni la régulation interne de l’AXP ni les transitoires inductifs. Le lot `python3 ../174-horloge/lancer.py CaptureJ CaptureP` est à exécuter une seule fois. Vérifier la fin et les empreintes des journaux avant `python3 cpu.py verification python3 verifier.py`. Aucune validation LTspice revendiquée sans ces journaux.

## Contrôle intermédiaire du découplage

Le [premier acquittement J](CaptureJ-partiel.csv) suffit à constater que le modèle LTspice passe sous la cible de 2,705 V. Entre 5 et 7 µs, 16 128 points donnent un minimum de **2,701185 V** à la caméra et de 2,704269 V sur U161. La caméra reste à cet instant 1,185 mV au-dessus de 2,700 V. La fenêtre ne couvre ni l’acquittement long ni le maintien. Le résultat est provisoire.

Le premier rapprochement donnait une différence de 363,21 µV. Les bancs LTspice utilisent 1 µF et six fois 100 nF, alors que le calcul de pire cas divise ces sept capacités par deux. Les 47 pF de ligne restent identiques. En conservant les deux bancs originaux et en rejouant le RC à capacité nominale, [l’écart tombe à 1,20 µV](CaptureJ-bref.csv) pour les deux pas. Le seuil de comparaison reste 5 µV. Le contrôle final compare séparément les six minima au nominal.

| Cuivre | Capacité effective | Min IO sur 35 µs, RC | Min logique sur 35 µs, RC |
|---|---:|---:|---:|
| J | 50 % | 2,700777 V | 2,703810 V |
| J | 100 % | 2,700915 V | 2,704008 V |
| P | 50 % | 2,703123 V | 2,706161 V |
| P | 100 % | 2,703254 V | 2,706340 V |

Passer de 50 à 100 % récupère 139 µV en J et 131 µV en P à la caméra. Le déficit dépasse encore 1,74 mV dans le meilleur de ces quatre cas. Conserver la priorité à la résistance série et aux retours. Ces résultats ne justifient aucun ajout de capacité à eux seuls.

Rejouer les [44 valeurs RC](Decouplage.csv) par `python3 cpu.py decouplage python3 nominal.py`. Pendant un calcul, `python3 cpu.py lecture python3 intermediaire.py /chemin/vers/CaptureJ.raw` lit les fenêtres terminées après contrôle du circuit et du pas. `python3 cpu.py bref-J python3 croiser.py J` vérifie le minimum sur l’acquittement bref. Les fenêtres sont semi-ouvertes. Le contrôle final sur journaux reste requis et la simulation à capacité nominale ne valide pas directement le coin à 50 %.

## Acquittement long J et référence CEM

La fenêtre LTspice de 12 à 18 µs est terminée. Les 48 192 points de ce créneau donnent au minimum **2,700917 V** à 17,004 µs sur le module, avec 12,106 mV perdus à l’aller et 2,978 mV au retour au même instant. La tension reste sous la cible de 2,705 V pendant les 6 µs et ne passe jamais sous 2,700 V sur cette fenêtre. U161 atteint 2,704009 V. Le minimum de la caméra se dégrade de 0,269 mV face à l’acquittement bref.

Le [contrôle aux pas natifs](duree.py) intègre les neuf états capacitifs en réintroduisant les changements de pente de l’excitation et les bascules de commande. Les [24 minima](CaptureJ-durees.csv) sur quatre fenêtres sont recoupés à 1,342 µV près. Les durées sous seuil interpolent les franchissements entre échantillons LTspice. Reproduction à la suite de intermediaire.py avec `python3 cpu.py nonuniforme python3 duree.py /chemin/vers/CaptureJ.raw` sur le lot en cours. Les tableaux conservent les résultats partiels. La validation des journaux complets reste ouverte. La perte résistive persistante doit être distinguée du bruit inductif dans la comparaison CEM.

## Trace J intégrale de 0 à 35 µs

La [lecture directe](brut.py) des 280 833 points LTspice vérifie les 15 colonnes, l’empreinte du circuit, la monotonie du temps et la présence du dernier point à 35 µs. Les [13 mesures recalculées](CaptureJ-brut.csv) comprennent dix minima ou valeurs ponctuelles, la moyenne au module et deux moyennes de courant. Les onze tensions concordent à moins de 1,342 µV avec le modèle modal. Les deux courants moyens ne disposent pas de ce recoupement. Le processus reste actif après écriture de la trace, sans journal finalisé lors du relevé. La vérification du journal natif et la seconde exécution P restent en attente.

| Point, capacités nominales sans TX | Tension minimale | Écart à 2,705 V |
|---|---:|---:|
| Module | 2,700917 V | −4,083 mV |
| U95 | 2,705370 V | +0,370 mV |
| U96 | 2,704240 V | −0,760 mV |
| U97 | 2,704685 V | −0,315 mV |
| U109 | 2,705438 V | +0,438 mV |
| U161 | 2,704009 V | −0,991 mV |

Le minimum au module apparaît à 17,004 µs. De 30 à 34,9 µs, les 39 279 points du [dernier créneau](CaptureJ-partiel.csv) restent sous la garde. Cette fenêtre entière dure 4,9 µs et reste au-dessus de 2,700 V. De 30 à 35 µs, la moyenne de 2,701097 V reste également sous la garde. L’écart persistant ne se résout donc pas en filtrant uniquement les pics. Ces conclusions concernent le modèle à pleine capacité. Le cas à demi-capacité en début de rapport est distinct.

[Archive locale](conserver.py) sous `~/.cache/cyclope-validation/H236/CaptureJ-<SHA256_RAW>.raw.gz`, 24 898 851 octets, décompressée et comparée octet par octet. Pour rejouer, placer le RAW décompressé et le circuit homonyme dans le même dossier jetable. Exécuter successivement sous contrôle CPU intermediaire.py, duree.py et brut.py avec le chemin du RAW. [Mesures CPU de lecture](ChargeLecture.csv). Une fois le journal final disponible, verifier.py accepte J ou P séparément. Sans argument, les deux journaux restent requis.
