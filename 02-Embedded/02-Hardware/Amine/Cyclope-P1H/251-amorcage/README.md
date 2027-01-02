# H251 · Isoler l’anomalie à la première commutation de U3

Le [pilote H248](../248-commutation/README.md) n’a pas atteint le niveau PG. Le premier [témoin H250](../250-temoin-u3/README.md) supprime les inductances des onze branches de condensateurs, tout en conservant la source, la bobine et la liaison vers le WROOM. Entre 307 et 310 µs, son entrée reste entre 3,291 et 3,320 V sur les 1 269 points archivés. Sur la même fenêtre, le pilote présente une excursion de −0,588 à 54,475 V. Ce contraste justifie de séparer les deux banques dès la première commutation. L’amorçage seul ne valide pas le régime établi.

## Plan de comparaison

| Banc | Entrée | Sortie | Fenêtre |
|---|---|---|---|
| H227 | Couplée | Couplée | Premiers extrema vérifiés sur la trace terminée |
| Direct | Sans inductances locales | Sans inductances locales | Trace partielle jusqu’à 310 µs |
| [TEntree](TEntree.cir) | Couplée | Sans inductances locales | 307 à 310 µs |
| [TSortie](TSortie.cir) | Sans inductances locales | Couplée | 307 à 310 µs |

Le [tableau](Comparaison.csv) ne contient que les cas effectivement vérifiés. Pour H227, les extrema des 500 premières microsecondes sont présents dans les points sauvegardés entre 307 et 310 µs. Pour Direct, la lecture de la trace compressée exclut la borne droite. Les témoins courts emploient les commandes de mesure du simulateur. La différence de méthode et la compression excluent une interprétation des écarts fins.

Les deux témoins partiels s’arrêtent par construction à 312 µs. Les paramètres électriques et le pas maximal de 25 ns sont identiques aux versions longues, contrôlés par [isoler.py](isoler.py). Seuls l’horizon et les douze mesures changent. Le taux de réduction du pas interne reste à la discrétion du solveur. Des excursions observées avec la seule banque d’entrée orienteraient le diagnostic vers la commutation à VIN. Une anomalie propre au réseau complet demanderait de vérifier les interactions. Aucun résultat n’autorise à ignorer les inductances physiques ni à dimensionner une protection sur les pics du macro-modèle.

Sous jetable.py à priorité basse, générer par python3 cpu.py banc python3 isoler.py puis exécuter python3 lancer.py TEntree TSortie. Les deux calculs sont admis individuellement et lancés en série. Rejouer python3 lecture.py comparaison python3 comparer.py après clôture. Les valeurs d’entrée de Direct ont été extraites par amorcage.py dans H248. Les quatre lignes de Comparaison.csv sont désormais présentes et vérifiées.

## Témoin avec banque d’entrée seule

Les douze mesures de [TEntree](TEntree.txt) sont disponibles. La banque d’entrée couplée suffit à reproduire une excursion de VIN de −0,587 à 52,803 V entre 307 et 310 µs, même lorsque les inductances des condensateurs de sortie sont retirées. À 311,9 µs, la sortie est à 17,0 mV et le courant de bobine pratiquement nul. Ce résultat porte sur le réseau complet d’entrée incluant les inductances propres et mutuelles. Il ne permet pas d’attribuer l’effet à une seule mutuelle ni de conclure à une surtension matérielle.

## Résultat des quatre configurations

Le [journal de la banque de sortie seule](TSortie.txt) confirme les douze mesures. Le contraste entre les réseaux est établi pour la première commutation dans cette version du macro-modèle.

| Inductances locales prises en compte | VIN minimum | VIN maximum | Maximum de L1 |
|---|---:|---:|---:|
| Aucune, Direct | 3,291 V | 3,320 V | 1,207 A |
| Sortie seule | 3,295 V | 3,320 V | 1,092 A |
| Entrée seule | −0,587 V | 52,803 V | 1,134 A |
| Entrée et sortie, H227 | −0,588 V | 54,475 V | 1,040 A |

Le réseau d’entrée suffit à produire la pointe dans ce test. Sa suppression du modèle fait disparaître cette pointe avec les deux configurations de sortie. L’essai sortie seule donne cependant un minimum de −7,412 mV sur VOUT et n’établit pas à lui seul un démarrage complet. Les témoins courts s’arrêtent avant PG et la mise en charge.

**Décision.** Conserver la vérification des deux banques physiques et la contrainte de placement. Le calcul à commutation avec inductances d’entrée ne permet pas de classer les copies. Le modèle sans inductances locales pourra servir à tester la régulation plus lente si le démarrage du témoin Direct aboutit. Garder séparées l’analyse des fronts de [H248](../248-commutation/README.md) et la qualification de la boucle active. Relever ou obtenir les fronts de courant réels au boîtier avant de modifier le filtrage.
