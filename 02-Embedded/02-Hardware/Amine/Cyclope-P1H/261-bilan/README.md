# H261 · Décision sur la monocarte Cyclope Gen3

**Conserver H227 comme référence de travail. Fabrication et mise sous tension bloquées.** Le WROOM, l’AXP2101, le TPS63802 et les interfaces restent inchangés. Aucun gain mesuré sur prototype. Les résultats ci-dessous proviennent des fichiers KiCad, des calculs de cuivre et des simulations indiquées.

## Comparaison électrique
À 3,70 V et 140 mΩ de cellule, [la comparaison à service identique](AvantApres.csv) montre que H227 réduit la résistance à chaud de la piste AL1 de 306,77 à 246,65 mΩ en J, soit 19,6 %. La résistance propre DOVDD vers J2 baisse de 29,1 %. Pendant la pointe, les pertes calculées des réseaux passent de 127,22 à 121,12 mW. La marge IO reste négative.

| Carte et section | Marge IO, capture 40 ms à 30,8 mA sur AL1 | Marge IO, pointe simultanée 100 µs à 100 mA | Chute boucle BAT à la pointe |
|---|---:|---:|---:|
| H155 J | −10,01 mV | −54,08 mV | 93,04 mV |
| H227 J | −7,28 mV | −44,93 mV | 87,08 mV |
| H227 P | −4,22 mV | −35,23 mV | 53,04 mV |

Le calcul suppose chaque phase établie. La pointe est une hypothèse à vérifier. Les colonnes de tension de [Marges](Marges.csv) sont les écarts signés aux seuils en volts, dont 2,705 V pour IO. Les 12 cartes et deux scénarios de cuivre donnent chacun [40 phases hors limite sur 85](Cas.csv), essais de contrainte inclus. Cette proportion ne prédit pas un taux de panne.


[Cartes](Cartes.csv) rassemble les estimations de boucles et le bilan à courants imposés. [Capture](Capture.csv) recalcule les courants en fonction des chutes selon [H232](../232-courant/README.md). Utiliser un seul de ces deux tableaux pour une comparaison donnée. Les empreintes de [17 réseaux](Cuivres.csv) permettent de reprendre six matrices par scénario sur H155 et d’en extraire onze à nouveau. Les [sources et empreintes des matrices](Matrices.csv) identifient les réemplois, dont H244 après retouche du marquage et V2 après changement des capacités, électriquement équivalents en continu à H227 et V1 respectivement.

Les hypothèses J et P éprouvent 80 % de largeur, 30 µm externes, 14 et 30 µm internes respectivement. P explore un autre empilage que celui des profils Druid. Le tube de via simulé a 15 µm locaux sur 60 % du périmètre et une longueur majorée de 10 %. Ces valeurs restent à contractualiser. Les [27 trajets](Reseaux.csv) utilisent le cuivre à 70 °C. La chute comprend les courants partagés. La perte propre I²R exclut les termes mutuels, donc sa somme ne donne pas la puissance totale. LX utilise le [témoin Direct](Bobine.csv) figé de 300 à 550 µs de [H254](../254-bobine/README.md), 0,886 A efficaces et 2,506 A crête. Les autres réseaux utilisent le cycle capture et émission de 200 ms. Les deux fenêtres ne sont pas simultanées.

## Écarts à traiter dans l’ordre

1. **Caméra.** Pour le profil distinct de [H236](../236-marge-io/README.md) à 23,60 mA sur AL1, la marge dynamique J vaut −4,223 mV sans émission et −4,003 mV en émission face à 2,705 V. Même avec U151 idéal sans émission il manque 0,107 mV. [Élargir seulement In2](../252-budget-al1/README.md) ne suffit pas. Relever simultanément AL1, entrée et sortie U151, DOVDD et masse au capteur, courant, XCLK et acquittement. Qualifier les deux résistances de nappe à chaud et le temps de décharge. Vérifier rail ouvert, retours hors tension et défaut interne U153 avant décision sur la supervision aval.
2. **Alimentation.** Confirmer le cuivre fini, la saturation à chaud de L1 et la limitation du port 5 V. Tester séparément charge seule et activité simultanée. Conserver ESD, limitation d’appel et blocage des retours. Vérifier PG, inhibition, décharge et reprise après défaut selon [H257](../257-reset/README.md) et [H258](../258-inhibition/README.md).
3. **CEM.** [V1](../245-cem/README.md) réduit l’inductance estimée en entrée de 5,326 à 4,869 nH, soit 8,6 %. Le pic baisse à 5 ns et se dégrade à 50 ns. V2 ralentit la décharge caméra. Aucun ajout retenu avant qualification active. Sur le WROOM, neuf cas sur 729 inversent le gain initial de [C22](../259-liaison/README.md). Sur [USB](../260-usb/README.md), la self augmente la conversion de mode de 3,69 dB dans un cas à 100 MHz.
4. **Fabrication.** Les [34 rapports DRC](Rapports.csv) et 12 contrôles ERC donnent zéro connexion restante, zéro écart de parité et zéro ERC. H155 a 108 violations projet. H227 et les dix copies en ont chacune 96. H227 donne 966 violations sous JLCPCB et 732 sous PCBWay. Les profils se lisent séparément. H244 atteint 943 et 709, avec 176 paires résiduelles selon le [contrôle exhaustif](../244-contours/README.md). Exiger zéro violation projet et fabricant applicable. Voir les [capacités publiées et limites](../230-fabricabilite/README.md) et les [plafonds de rapport](../243-plafonds/README.md). Le [gain de vias](Vias.csv) se limite à un sur 319.
5. **Intégration.** [X5.5](../240-contact/README.md) dépasse la coque de 5,5 × 1 × 1 mm sur les trois axes. Avec pack de 27 g et kit compact, le maximum estimé atteint 55,561 g en cuivre interne 18 µm et 55,777 g en 35 µm. Il faut récupérer au moins 5,561 g dans le premier cas. Aucune dérogation acquise. Confirmer accès J2 et J3, pince réversible et températures peau et cellule avec le [profil d’images](../241-images/README.md).

## Reproduction

Dans le répertoire H261, lancer sous environnement jetable à priorité basse chaque étape après la précédente. Le contrôleur intégré mesure la charge globale sur cinq secondes avant chaque admission. Les journaux sont [ChargeCPU](ChargeCPU.csv) et [ChargeAudit](ChargeAudit.csv).

```bash
bash extraction.sh
python3 audit.py cartes python3 cartes.py
python3 audit.py bilan python3 comparer.py
python3 audit.py registre python3 registre.py
```

Le [registre](Registre.csv) conserve 269 observations historiques et leur provenance. Des observations peuvent porter sur le même défaut. Les [nouveaux essais requis](AMDEC.csv) restent ouverts.
