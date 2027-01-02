# H272 · Réglage de V33 et marge de reset en régime PWM

**R9 reste en 0402 sur H227.** À charges imposées et en régime PWM établi, le calcul laisse au minimum 47,24 mV entre la tension de U81 et son seuil haut. L’hypothèse de R9 plus précise porterait cette garde à 81,04 mV sur le maillage fin. Cette différence ne suffit pas à justifier un changement de format. Les fronts, le démarrage, les perturbations de MR et le fonctionnement en économie d’énergie restent ouverts.

## Résultats

Les extrema du [tableau](Resume.csv) ne surviennent pas tous au même instant ni sous la même charge. Chaque garde est calculée sur une combinaison cohérente de température et de courants. La [liste détaillée](Plages.csv) conserve les échecs de H232. La sélection Filtre isole uniquement les cas qui satisfaisaient ses critères. Les charges de veille et les charges impossibles sont incluses dans Tous comme exercices de sensibilité, sans prétendre qu’elles peuvent toutes être atteintes en PWM.

| Cuivre et R9 | Plage théorique à U3 | Garde basse U81 | Garde WROOM à 3 V | Garde WROOM à 3,6 V |
|---|---:|---:|---:|---:|
| J, origine | 3,199 à 3,446 V | 48,64 mV | 160,15 mV | 185,59 mV |
| P, origine | 3,199 à 3,439 V | 47,24 mV | 178,37 mV | 183,53 mV |
| J, précision | 3,232 à 3,410 V | 82,45 mV | 193,93 mV | 221,20 mV |
| P, précision | 3,233 à 3,403 V | 81,04 mV | 212,16 mV | 219,33 mV |

Le calcul de [H269](../269-supervision/README.md) impose une tension de sortie indépendante du pont. Ici la sortie découle de la référence et des tensions locales. La différence explique pourquoi le cas imposé à 3,094 V peut empêcher la libération de U81 alors que le calcul PWM laisse une marge. Les [broches de H227](../257-reset/Broches.csv) relient MODE à la masse. Le [TPS63802, pages 4, 6 et 15](https://www.ti.com/lit/ds/symlink/tps63802.pdf) peut ainsi passer en PFM. La précision annoncée de ±1 % concerne le PWM. L’appliquer comme garantie à faible charge invaliderait le raisonnement. La plage du [MAX811T, page 2](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf#page=2) justifie de prendre le seuil supérieur de 3,15 V.

## Modèle du diviseur

Les [calculs](boucle.py) prennent U3.8 comme référence électrique. A est le potentiel de U3.3, B celui de R10.2 et H la chute de U3.6 vers R9.1. La tension de sortie vaut alors

```text
VFB = A + Vref
V33 = H + VFB + (VFB − B) × R9 / R10 + IFB × R9
```

La référence interne vaut 500 mV au nominal. Le balayage étend prudemment le courant de polarisation à ±100 nA. Pour chaque branche du pont, la dérive de température est ajoutée dans le sens défavorable à la tolérance de fabrication avec une référence à 25 °C. Les températures discrètes 0, 20 et 70 °C reprennent les phases H232. L’hypothèse thermique impose la même température au cuivre et aux deux résistances. Les charges sont figées au courant de H232, sans rétroaction sur le rendement ni l’impédance du pack.

- R9 de la [BOM](../155-serigraphie/BOM.csv) vaut 280 kΩ. La [fiche secondaire 0402WGF2803TCE](https://www.origin-ic.com/products/detail/0402WGF2803TCE/15989041) indique ±1 % et 100 ppm/°C. À confirmer sur la fiche du lot C46006.
- [R10 C852808](https://jlcpcb.com/partdetail/YAGEO-RT0402BRD0749K9L/C852808) vaut 49,9 kΩ à ±0,1 % et 25 ppm/°C.
- L’option de précision reprend les caractéristiques de [C1727377](https://jlcpcb.com/partdetail/VishayIntertech-TNPW0603280KBEEN/C1727377), 280 kΩ à ±0,1 % et 25 ppm/°C. Cette référence Extended en 0603 nécessite une autre empreinte. Stock et prix non confirmés. Elle ajouterait une référence si R85 conserve C46006. Aucun remplacement retenu.

Les huit matrices ajoutent les trois prises de mesure aux [ports H269](../269-supervision/ports.py). La représentation des nouvelles pastilles par des surfaces équipotentielles déplace la résistance de retour radio de −0,757 mΩ à 20 °C sur J fin, soit environ 0,32 mV à 355 mA et 70 °C. Le [contrôle](Contacts.csv) conserve cette incertitude entre modèles. La tension d’AGND et la masse du pont doivent être observées séparément. La correction maximale calculée du point de consigne par le cuivre atteint 31,40 mV en J. Une vérification au seul pad de sortie omet le risque de décalage entre les références locales.

## Recoupement et limites

Le tableau présente le maillage fin. Les 10 880 combinaisons couvrent deux maillages, les deux hypothèses de cuivre, deux précisions, 85 régimes et seize combinaisons de signes. Les deux maillages donnent moins de 1 mV de différence sur chacune des tensions extrêmes vérifiées. Les cas J préliminaires ont été retrouvés à l’identique dans le calcul complet.

Le [banc LTspice](Pont.cir) résout le pont par un amplificateur idéal de gain 10⁹ avec les décalages de potentiel imposés. Les [96 mesures](Pont.txt) recoupent les extrema de chaque profil à [0,158 µV près](Verification.csv). Ce test vérifie les signes et le calcul du pont. Il n’emploie pas le modèle de commutation du fabricant et ne mesure aucune marge de phase. Le contrôle distinct de [H271](../271-banc/README.md) reste nécessaire. Sur banc, observer simultanément V33 au convertisseur et au superviseur, AGND, retour de R10, MR et ESP_EN, notamment lors de la sortie de veille et du passage PFM vers PWM.

Rejouer les extractions dans une copie sans matrices avec `bash suite.sh`, puis `bash calcul.sh` en environnement jetable à basse priorité. Le [journal CPU](ChargeCPU.csv) conserve les attentes et admissions. Le [contrôle](comparer.py) vérifie que la plage de précision reste incluse dans celle du pont initial.
