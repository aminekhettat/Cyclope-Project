# H256 · Préparation des comparaisons de régulation

**Réserve H271.** Le banc utilise une liaison U3 vers U4 de 176,04 mΩ en J. La [correction du trajet de masse](../271-banc/README.md) donne 114,76 mΩ. Conserver ces résultats comme témoins historiques.

**Trois circuits préparés et contrôlés. Aucun résultat de régulation disponible pour ces trois cas.** Le [générateur](reduire.py) repart des quatre fichiers H248. Il reproduit [Direct](../250-temoin-u3/Direct.cir) à l’octet près, puis vérifie la liste exhaustive des [différences](Delta.csv). Les onze capacités conservent leur ESR de 20 mΩ. La liaison U3 vers le WROOM conserve son inductance, ainsi que la source. Les onze inductances locales et les 39 couplages retirés rendent ce contrôle impropre à qualifier le bruit de commutation. Conserver les analyses [H245](../245-cem/README.md) et [H246](../246-v33/README.md) pour les différences de géométrie.

| Comparaison | Paramètre isolé |
|---|---|
| [DirectV1](DirectV1.cir) face à Direct | −0,626 mΩ sur la source et +0,35 nΩ sur la liaison au WROOM. À 1,521 A figé, l’écart de chute source vaut 0,95 mV. |
| [DirectC22](DirectC22.cir) face à DirectV1 | C22 effectif de 50 à 500 nF |
| [DirectV2](DirectV2.cir) face à DirectC22 | C7 et C8 effectifs de 50 à 500 nF chacun |

Les trois autres modifications de V2 sur les rails caméra restent hors de ce modèle. Le retard de décharge identifié en H245 reste bloquant.

Le [lanceur](lancer.py) exige la présélection du témoin complet par [H248](../248-commutation/bilan.py) et son journal lié au circuit. Le seuil de 2,8 V du banc permet de vérifier que la charge commandée est effectivement appliquée. Il ne valide pas les tensions du WROOM. Le [témoin](../250-temoin-u3/README.md) atteint désormais 2 V sur PG et applique le premier palier à 195 mA. Les [douze mesures](../250-temoin-u3/Ecarts.csv) sont vérifiées sur les 800 µs du témoin. La séquence DirectV1, DirectC22 puis DirectV2 est engagée sous jetable.py. Comparer les échelons avec les mêmes fronts et vérifier aussi la fin de rampe, le relâchement et l’ondulation. Une réponse transitoire favorable seule ne prouve pas la marge de phase.

[observer.py](observer.py) conserve les traces binaires du même lot dans le cache local H256. Chaque [archivage](archive.py) attend le dernier pas de 800 µs et deux lectures identiques avant de comprimer puis relire le fichier. Les empreintes du circuit et du binaire permettent de rattacher les calculs aux [contrôles du témoin](../250-temoin-u3/README.md). Une empreinte seule ne démontre ni la réussite des douze mesures ni le respect des marges.
