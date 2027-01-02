# H252 · Peut-on rétablir la garde caméra en élargissant AL1 sur In2 ?

**Non dans le scénario de référence.** Avec 175 mΩ à chaud pour U151 et 20 mΩ par branche de nappe à 25 °C, le seul élargissement des deux tronçons internes ne permet pas de retrouver 2,705 V au module. Cela vaut dans les deux scénarios de cuivre H232, à implantation, vias, autres pistes, plans et étages extérieurs fixes. H227 reste intacte. Aucune variante de routage à fabriquer n’est créée.

## Résultat électrique

[Répartition à 70 °C](Contributions.csv) en mΩ entre U1.18 et U151.1, hors interrupteur. J et P reprennent les hypothèses de section réduite de [H232](../232-courant/README.md). Elles ne constituent pas une garantie du fabricant.

| Cuivre | Recto | Verso | Tubes | In2 actuelle | Total actuel | Total si In2 occupe tout l’espace accessible | Borne inférieure optimiste du total |
|---|---:|---:|---:|---:|---:|---:|---:|
| J | 19,00 | 29,96 | 16,08 | 181,62 | 246,65 | 175,58 | 95,25 |
| P | 19,00 | 29,96 | 16,08 | 84,75 | 149,79 | 116,62 | 79,14 |

La [fenêtre RC H236](../236-marge-io/Seuils.csv) donne un total AL1 + U151 inférieur à 243 mΩ en J et 245 mΩ en P. Après retrait de 175 mΩ, AL1 doit donc rester strictement sous 68 ou 70 mΩ. Même la borne la plus favorable est trop élevée de 27,25 ou 9,14 mΩ. Le [budget](Budget.csv) sépare la valeur testée qui passe de celle qui échoue, distantes de 1 mΩ.

### Rejeu dynamique

[28 essais RC](Rejeu.csv) à 24 MHz, 50 % de capacité, 2,716 V en amont et cuivre à 70 °C. Le tableau indique la marge minimale IO en mV face à 2,705 V pendant la séquence sans émission. Le calcul inclut les contacts, le retour commun et l’acquittement. Les cas avec émission figurent dans le fichier.

| Géométrie AL1 | Nappe par branche en mΩ | U151 en mΩ | J | P |
|---|---:|---:|---:|---:|
| H227 | 20 | 175 | −4,223 | −1,877 |
| Borne inférieure optimiste | 20 | 175 | −0,663 | −0,215 |
| In2 étendue | 20 | 175 | −2,552 | −1,097 |
| In2 étendue | 10 | 175 | −1,289 | +0,166 |
| In2 étendue | 20 | 60 | +0,153 | +1,609 |
| In2 étendue | 10 | 100 | +0,475 | +1,931 |
| H227 | 10 | 40 | +0,215 | +2,562 |

**Décision.** Mesurer une branche complète entre J2 et le module, connecteur compris, puis le retour chargé de tous les rails. À 10 mΩ par branche, la cible de résistance maximale du commutateur sur le cuivre actuel tombe à 48,35 mΩ dans J. À 20 mΩ, même un interrupteur idéal ne suffit pas en J. Les 40, 60 et 100 mΩ sont des hypothèses exploratoires. Les points catalogue et leurs limites sont détaillés en [H180](../180-budget/README.md). Aucun remplacement de U151 n’est validé. Préserver la rampe, la décharge, l’isolation hors tension et la gestion du retour inverse. Les faibles marges positives ne couvrent pas les perturbations d’horloge de [H249](../249-couplage-camera/README.md) et ne prouvent pas la conformité du module.

## Démonstration géométrique

1. Les [îlots de cuivre](Ilots.csv) et [segments](Segments.csv) de H227 montrent un chemin série sans dérivation de puissance. De U1.18 à U151.1, les vias sont traversés dans l’ordre 2, 4, 1, 0, 5, 3. Ces indices appartiennent au solveur. Les plans In1 ne transportent aucun courant de ce net. TP22 et le réseau de mesure sont conservés. Les injections unitaires H232 vérifient que chaque tronçon de tube est soit traversé par la totalité du courant, soit inactif.
2. Sur In2, enlever de l’enveloppe rectangulaire du PCB les obstacles de cuivre étrangers dilatés de 0,15 mm, en respectant le retrait de 0,50 mm. Ajouter le cuivre AL1 initial et les trous de ses vias pour calculer des surfaces volontairement généreuses. Le rectangle inclut la largeur du dessin de contour, sans déduire le décrochement ni l’exclusion RF. Le calcul ne propose aucune occupation de ces zones sur le produit. Leurs contraintes restent applicables. Aucune règle KiCad n’est modifiée.
3. Les [deux composantes accessibles](Espace.csv) restent séparées et n’atteignent aucun autre via AL1. La première offre au plus 26,09 mm² pour 16,55 mm entre centres, la seconde 12,74 mm² pour 9,43 mm. Pour chaque portion, projeter le courant surfacique sur l’axe des centres. Sa composante intégrée sur chaque coupe entre les contacts vaut le courant imposé par conservation. En intégrant les coupes, puis en appliquant Cauchy-Schwarz, on obtient **R ≥ R□ × d² / S**. La distance d retire 0,40 mm pour les deux rayons de contact et S englobe toute la surface disponible, y compris les impasses. Les [bornes de chaque tronçon](Bornes.csv) s’additionnent. Cette borne porte sur le domaine polygonal extrait et sur les résistances fixes estimées par H232. Elle ne s’étend pas à un déplacement de vias ou à une liaison parallèle sur une autre couche.
4. Le calcul par éléments finis réemploie le solveur H232 avec les deux surfaces étendues virtuellement, trous retirés. Les [maillages de 40 µm](Maximum-0.04.csv) et [20 µm](Maximum-0.02.csv) donnent 146,632 et 146,741 mΩ à 20 °C en J. Au pas fin, 149 600 nœuds et un résidu de 1,7 × 10⁻¹⁰ A. Le passage à P multiplie uniquement la résistance interne par 14/30, car les deux îlots sont en série avec des contacts équipotentiels. Le rapport est vérifié sur les deux extractions H232 originales. L’écart de discrétisation sur le total étendu à chaud reste inférieur à 0,14 mΩ.
5. Le rejeu H236 remplace uniquement la résistance série. La chute et les impédances aval, les autres charges et le retour sont conservés. La première ligne reproduit les témoins historiques à moins de 0,001 µV. Cette précision vérifie le transfert numérique, sans valeur de tolérance matérielle.

## Reproduction

Dans ce dossier, sous jetable.py à priorité basse, utiliser successivement python3 cpu.py avec un libellé propre puis les commandes python3 maximum.py 0.04, python3 maximum.py 0.02, python3 bornes.py et python3 rejeu.py. Les deux premières importent topologie.py et espace.py. Le hash du PCB est contrôlé à la lecture. Les résultats se rapportent uniquement à la carte H227.
