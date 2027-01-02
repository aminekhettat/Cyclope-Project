# H276 · Coupure du courant d’entrée du TPS63802

**Conserver H227.** La résistance série de C7 ne résout pas le cas à 5 ns. Aucune valeur supplémentaire ni reprise de piste retenue. La tension simulée concerne la jonction VIN–GND aux bornes de U3 dans un réseau passif soumis à un courant imposé. La forme du courant réel reste inconnue.

La [fiche TI, page 5](https://www.ti.com/lit/ds/symlink/tps63802.pdf#page=5) indique 5,5 V en fonctionnement et 6 V au maximum absolu sur VIN. L’exception brève sur les nœuds de commutation ne s’applique pas à VIN. Une valeur simulée supérieure à 6 V signale un scénario dangereux à instruire.

## Quel gain faudrait-il obtenir ?

[Maxima sur les cinq capacités de port](Limites.csv), à 4,4 V, pour le même premier appel. La dernière colonne donne un point de la grille qui passe à 5 ns en réduisant artificiellement la matrice inductive des trois boucles locales hors ESL. La résistance reste constante. Ce facteur ne correspond pas à une réduction proportionnelle des longueurs de pistes.

| Carte | 5 ns | 7 ns | 8 ns | 9 ns | Facteur cuivre, L équivalente, pic |
|---|---:|---:|---:|---:|---|
| H227 | 6,175 V | 5,668 V | 5,529 V | 5,404 V | 0,50 · 2,459 nH · 5,428 V |
| V1 | 6,032 V | 5,573 V | 5,426 V | 5,314 V | 0,55 · 2,466 nH · 5,430 V |
| V2 | 6,034 V | 5,564 V | 5,418 V | 5,304 V | 0,55 · 2,466 nH · 5,420 V |

H227 au facteur 0,55 reste 9,7 mV au-dessus de la limite. À 0,60, V1 manque de 2,25 mV et V2 conserve seulement 8,55 mV. L’incertitude du modèle empêche de départager ces deux derniers cas. Le déplacement réel de C7 et C18 fait passer L équivalente de 4,206 à 3,916 nH. Cette réduction de 6,9 % inclut l’ESL et la branche amont. L’écart à 2,466 nH reste considérable.

## Ce qui a été testé

- [Réseau H274](../274-amortissement/README.md) à 70 °C, maillage fin J, résistances mutuelles comprises. Amont 20 nH, 90 mΩ en plus du cuivre. État de repos préchargé. Montée linéaire en 110,906 ns obtenue avec 470 nH et une excursion supposée de 1,03827 A. La coupure représente le courant prélevé à VIN. Le courant de bobine peut continuer à circuler en interne.
- [2 160 sondages](ESR.csv) à 5 ns. Pour chaque carte, port de 10, 50, 100, 300 ou 500 pF, seize ESR de C7 de 0 à 100 kΩ, capacité commune de 25, 50 ou 100 % du nominal et ESL de 0,2, 0,5 ou 1 nH par condensateur local. Les extrêmes sont des limites mathématiques. Même le plus faible sondage atteint 6,049 V sur H227, 5,939 V sur V1 et 5,936 V sur V2.
- À chaque sondage, on évalue la tension après le début de la descente au plus court des deux délais entre la durée du front et π√(Léquiv Cport). Cette valeur fournit une borne inférieure du pic. [Balayage](Balayage.csv) et [frontières locales](Objectifs.csv) à 20 mΩ, 50 % et 0,5 nH. Sur H227, le sondage le plus contraignant exige environ 7,98 ns pour 5,5 V. À 8 ns, une crête ultérieure dépasse encore la limite.
- [255 transitoires](Cretes.csv) à ces mêmes paramètres, jusqu’à 160 ns après le front. Les extrema aux pas de 10 et 5 ps diffèrent au plus de 0,356 mV. [Six valeurs LTspice](Accord.csv) à 50 pF et 20 mΩ ou 1 Ω de C7 concordent à 101 µV près aux instants de sondage. Le [journal](Coupure.txt) porte l’empreinte du [circuit](Coupure.cir). Les six vérifications valident le calcul aux points indiqués, sans qualifier le modèle physique.

## Décision de vérification

Obtenir l’enveloppe du courant commuté et l’impédance d’entrée du boîtier. Sur prototype autorisé ultérieurement, relever VIN directement entre U3.10 et U3.8 au démarrage puis en régime établi, aux extrêmes de source, de charge et de température. Documenter bande passante, capacité de sonde et incertitude sur le maximum. Inclure la sonde dans le modèle puisque le pire port passe de 50 à 500 pF suivant la carte. Vérifier également l’accumulation sur plusieurs périodes. Aucun réglage du front interne par firmware n’est présumé. [AMDEC](AMDEC.csv) ouverte.

## Reproduction

Dans le dossier de travail jetable à basse priorité avec les dépendances H274, conserver les résultats hors des temporaires. Les lanceurs appliquent la garde CPU. Le journal LTspice existant est conservé.

```bash
python3 cpu.py grille python3 calcul.py
python3 lecture.py seuils python3 objectif.py
python3 cpu.py banc python3 banc.py
python3 lancer.py
python3 cpu.py validation python3 verifier.py
```
