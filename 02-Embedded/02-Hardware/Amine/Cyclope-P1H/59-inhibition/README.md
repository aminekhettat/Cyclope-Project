# H59 · Bloquer les signaux caméra en cas de perte de commande

**Décision.** Poursuivre les essais avec une inhibition locale liée à la commande du cœur. L’option la plus robuste de ce lot conserve le réseau RN281 et ajoute en parallèle sur PWDN un rappel 4,7 kΩ récupéré par changement de fonction et de valeur de R163. Aucun changement de la carte. La disparition des sources étudiée en H57 et la validité de l’autorisation amont restent bloquantes.

## Architecture étudiée

- Faire suivre la commande active haute de DVDD par un [74LVC1G17](https://assets.nexperia.com/documents/data-sheet/74LVC1G17.pdf) à hystérésis, avec R153 de 4,7 kΩ à la masse sur la commande brute. Celle-ci attaque toujours le TLV75515P directement. Le signal régénéré commande les trois circuits suivants sous DOVDD.
- Remplacer U161 par un [74LVC1G08](https://assets.nexperia.com/documents/data-sheet/74LVC1G08.pdf). Avec GPIO11 sur la deuxième entrée et R164 à la masse, la perte d’autorisation impose zéro à XVCLK même si GPIO11 reste haut. GPIO38 devient disponible. Requalifier les fronts à 24 MHz et les impulsions tronquées lors de la coupure.
- Ajouter un [74LVC1G07](https://assets.nexperia.com/documents/data-sheet/74LVC1G07.pdf) à drain ouvert sur RESETB en parallèle de GPIO12. L’un ou l’autre peut imposer le reset. La disparition du reset matériel dès que EN remonte oblige à maintenir le reset logiciel avant et pendant l’établissement des rails.
- Interposer un [74LVC1G66](https://assets.nexperia.com/documents/data-sheet/74LVC1G66.pdf) entre GPIO13 et PWDN. Ouvrir ce chemin sur défaut pour que le rappel côté caméra puisse vaincre un GPIO bloqué bas. Vérifier les tensions admissibles sur les bornes analogiques quand DOVDD disparaît. SDA et SCL restent inchangés.

Le [relevé JLCPCB](catalogue.csv) indique les quatre circuits disponibles au moment de la consultation. Les quatre totalisent 0,1481 à 0,2968 USD contre 0,0276 à 0,0564 pour U161 seul. Trois circuits supplémentaires portent le plancher de H56 à 112 poses, avant découplages supplémentaires. Avec un condensateur par nouveau circuit, prévoir 115 poses. R153 et le nouveau rôle de R163 utilisent le code 0402 C25900 déjà prévu pour R21. À 3,3 V la modification de R153 ajoute environ 0,37 mA pendant la commande haute. À 2,8 V le rappel supplémentaire absorbe jusqu’à 0,60 mA quand PWDN est bas. Sur deux heures cela représente environ 5,8 mWh cumulés sur les rails hors pertes et consommation des portes. À comparer à la marge d’autonomie réelle. Le coût et les poses restent à réduire.

## Résultats LTspice 26.2.1

[Critères](exigences.md) · [Comparaison directe](bilan-repli.csv) · [Hystérésis](bilan-schmitt.csv) · [Marges](marges.csv) · [Rappel PWDN](pwd.csv)

Les défauts 0 et 1 forcent EN bas, 2 et 3 le laissent flottant avec son rappel. Les cas impairs maintiennent les drains GPIO13 et GPIO38 passants. GPIO12 est relâché dans tous les cas de capture. La source d’horloge est supposée bloquée haute pour éprouver le retour au niveau bas. Une sortie trois états peut retenir ce niveau sans produire de nouvelles impulsions. Le test exige ici un niveau bas explicite.

| Montage | Trois états sûrs entre 1,5 et 2,98 µs après le défaut | Observation |
|---|---:|---|
| 0, témoin avec GPIO38 | 0/32 | RESETB reste haut |
| 1, porte ET et drain de reset | 16/32 | GPIO13 peut bloquer PWDN |
| 2, avec interrupteur | 30/32 | Front EN flottant jusqu’à 463 ns/V |
| 2, hystérésis et 10 kΩ | 28/32 | PWDN peut arriver trop tard |
| 2, hystérésis et 4,7 kΩ | 32/32 | Deux échecs à 1 µs |

Le 74LVC1G07 demande une transition de 10 ns/V au maximum au-dessus de 2,7 V. La pente moyenne simulée entre 2 et 0,8 V après régénération atteint 2,96 ns/V au pire. Mesurer aussi la pente locale sur le montage. Les bornes de commutation du modèle simplifié restent à vérifier à 2,8 V.

Sur le [banc TI](coeurH59.cir) repris de H57, un front de commande de 2 ns donne une première sortie de plage à 805,55 ns en commande active et 1 255,25 ns en haute impédance. La marge calculée pour RESETB et XVCLK est au moins 688 ns. Le tableau suivant utilise le cas de cœur le plus rapide de chaque mode. Les temps proviennent de deux bancs distincts synchronisés sur la perte de commande.

| Rappel haut avec tolérance | PWDN 100 pF | PWDN 150 pF | Courant simulé pendant la capture |
|---|---:|---:|---:|
| 2 222 Ω | +16 ns | −325 ns, 10 échecs sur 32 | 1,27 mA |
| 1 515 Ω | +374 ns | +211 ns | 1,84 mA |
| 1 010 Ω | +513 ns | +420 ns | 2,72 mA |

2,2 kΩ en parallèle avec 4,7 kΩ donne 1 499 Ω environ, soit 1 514 Ω à +1 %. Le point 1 515 Ω approche la borne lente. Les courants du tableau concernent cette série de résistances majorées. Vérifier le courant et VOL avec résistances minimales. La limite interne de 80 % pour le haut et 20 % pour le bas ne vaut pas garantie de l’OV3660 à 2,8 V.

## Portée et reproduction

Les 96 cas directs, 64 avec mise en forme, 64 répétitions instrumentées, 8 cas de cœur et 192 essais de rappel totalisent 424 exécutions. Les huit coins combinent DOVDD 2,716 ou 2,884 V, rappels internes supposés de 10 ou 100 kΩ et deux ensembles de charges et de résistances de pilote. Les capacités et seuils sont corrélés dans chaque ensemble. Les portes sont des substituts comportementaux avec interrupteurs, résistances et délais RC. Le banc cœur utilise les modèles TI et empreintes de fichiers [H57](../57-arret-camera/README.md). Conserver la réserve numérique de LTspice sur le coefficient d’émission 0,01 du modèle. La résolution du franchissement et la dispersion du composant ne permettent pas de qualifier une marge de 16 ns.

Générer les variantes avec python3 variante.py et python3 coeur.py puis lancer les cinq fichiers .cir en mode batch. Les journaux suffisent pour rejouer les contrôles avec python3 -B controle.py, python3 -B controle.py --schmitt et python3 -B marges.py. Vérifier ensuite les montées, arrêts brutaux et reprises avec DOVDD variable, le maintien des alimentations, la logique amont et les retours hors tension. Le schéma reste en attente.
