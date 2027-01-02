# H270 · Révision des simulations passives de V33

**Conserver H227.** La correction de la résistance de retour confirme l’intérêt de C22 sur les fronts rapides. Les résultats restent insuffisants pour modifier la carte. L’écart dépend de la chronologie des fronts et des capacités effectives, et les pics locaux sur U3 restent excessifs dans le modèle choisi.

## Correction

Les [deux trajets](../271-banc/Trajets.csv) entre le convertisseur et le WROOM ont chacun leurs deux bornes dans les matrices de H232. La somme de leurs résistances propres, multipliée par 1,1965 à 70 °C, est de 114,762 mΩ en J et 69,413 mΩ en P. H246 utilisait une combinaison inadaptée des ports radio et buck sur GND. Les [180 réponses](Resultats.csv) reprennent toutes les sollicitations de H246. Les deux matrices d’inductances sont vérifiées identiques à l’octet près. Aucune correction des inductances ou des condensateurs.

## Comparaison des fronts décalés

Pics absolus en mV pour les [1 560 essais](Decalages.csv) de H247 rejoués avec la correction. Fronts rapides 5 ns sur U3 et 100 ns au WROOM. Fronts lents dix fois plus longs. Chaque maximum est recherché séparément.

| Cas | U3 rapide | WROOM rapide | U3 lent | WROOM lent | Essais U3 lents au-dessus de 50 mV sur 156 |
|---|---:|---:|---:|---:|---:|
| H227 | 313,53 | 50,50 | 73,07 | 33,43 | 102 |
| V1 | 313,53 | 50,50 | 73,07 | 33,43 | 102 |
| V1 avec C22 seul modifié | 313,51 | 34,77 | 72,93 | 31,92 | 102 |
| V1 avec C8 seul modifié | 308,85 | 50,45 | 53,35 | 33,10 | 2 |
| V2 | 308,88 | 34,60 | 53,18 | 31,85 | 2 |

Les [70 comparaisons](Revision.csv) confrontent les essais à paramètres identiques. C22 améliore les 156 scénarios rapides au WROOM. À fronts lents, 50 cas se dégradent, jusqu’à 0,976 mV. Le pire pic de U3 lent de V2 atteint 53,18 mV contre 38,43 mV à fronts simultanés. La valeur de 50 mV est un budget interne.

Sur les [432 calculs d’enveloppe](Enveloppe.csv), lorsque les capacités perdent la même fraction de leur valeur, la [borne rapide au WROOM](Sensibilite.csv) passe de 54,78 mV pour V1 à 38,95 mV avec C22 seul, et 38,85 mV pour V2. La recherche combine les extrema sur une grille temporelle. Elle ne prouve pas une limite physique continue. Le bénéfice marginal de V2 au WROOM ne justifie pas le retard de décharge caméra de H245. Le modèle linéaire omet la boucle de commande, le boîtier du WROOM et les champs rayonnés.

## Vérification

Les contrôles de [H247](../247-dephasage/README.md) sont repris à pas divisé par deux. L’écart maximal sur les pics est inférieur à 0,004 mV. Le bilan d’[énergie](Energie.csv) donne un résidu relatif maximal de 0,0000187. Rejouer `bash suite.sh` puis `python3 lecture.py recoupe python3 verifier.py` en environnement jetable à basse priorité. [Admission CPU](ChargeCPU.csv) et [relecture](ChargeLecture.csv). Les essais à commutation [H271](../271-banc/README.md) traitent séparément la régulation.
