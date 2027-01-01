# H98 · Validation des deux voies 2,8 V de l’OV3660

**Décision de conception.** Garder le TPS22917DBVR pour les essais, comparer CT = 330 pF et le TPS22916CYFPR compact. Suspendre la commande absolue du cœur à 6 ms. La spécification de retour admissible dans les ALDO reste indispensable avant de valider ces options. Aucun changement de la carte produit.

## Pourquoi séquencer sur mesure

Les cinq bancs LTspice totalisent 142 cas comportementaux. Les [tables TI du TPS22916](https://www.ti.com/lit/ds/symlink/tps22916.pdf) et [du TPS22917](https://www.ti.com/lit/ds/symlink/tps22917.pdf) fournissent les pentes et temps typiques aux tensions voisines 1,8 et 3,6 V. Leur utilisation à 2,8 V donne des sensibilités. Les charges des tables diffèrent des charges simulées. Les modèles internes de commutation et de protection ne sont pas validés.

| Variante | Pic maximal du banc de pente, mA | IO sous 2,7 V à 4 ms | AV sous 2,6 V à 6 ms |
|---|---:|---:|---:|
| 16B |149,70|0/6|0/6|
| 16C |45,14|3/6|3/6|
| 17 CT 1 nF |40,98|6/6|6/6|
| 17 CT 470 pF ±5 % |48,48|0/4|0/4|
| 17 CT 330 pF ±5 % |54,23|0/4|0/4|

Le pic estime la charge à pente locale imposée, jusqu’à 3,2 µF et 35 mA. Avec une décharge de 150 Ω typique, compter jusqu’à 636 µs pour atteindre 0,3 V dans ce banc. Le banc de séquence reconstruit séparément une rampe linéaire atteignant 90 % à tON avec le temps de montée 10–90 % publié. IO et AV démarrent sur ordre à 1 et 4 ms, sous 220 et 80 Ω avec 2 µF. Le balayage principal couvre 2,716 à 2,884 V. Les variantes CT donnent au pire 65 et 641 µs de réserve AV respectivement à 470 et 330 pF, avant dispersion du circuit et délai de confirmation.

**Allocation firmware et matériel.** Maintenir RESETB actif, PWDN haut, XCLK bloqué et SCCB libéré. Contrôler chaque ALDO en amont par ADC, autoriser sa voie puis qualifier la tension aval durablement avant de lancer la temporisation inter-rails. Procéder dans l’ordre IO, AV, cœur. Sur délai dépassé, couper en ordre inverse, contrôler la décharge, journaliser et inhiber la reprise. Valider physiquement le point aval, le délai de mesure et les tolérances sur module avant de figer les seuils. Une lecture en amont seule ne permet pas de confirmer le démarrage.

## Retour dans un ALDO en chute

Canal conducteur de 150 ou 175 mΩ, capacités de 1 ou 2,2 µF, charge résistive équivalant à 12,8 ou 35 mA à 2,8 V. La source imposée absorbe le courant sans limitation. Maxima sur huit cas par ligne pour une chute vers 1,2 V.

| Durée, µs | Pic inverse, mA | Charge, µC | Cas dépassant 500 mA |
|---:|---:|---:|---:|
|5|697,55|3,459|4|
|50|64,82|3,052|0|
|500|1,55|0,082|0|

Les deux familles annoncent environ 500 mA de détection inverse typique en conduction. Le délai spécifié avec 200 mV de différentiel ne couvre pas nécessairement ces essais. Même la chute de 50 µs peut renvoyer 3 µC sans atteindre ce seuil. Une ouverture effective 1 µs après le début du défaut laisse jusqu’à 658,42 mA et 0,470 µC. Une ouverture anticipée de 1 µs annule le retour dans ce modèle idéal. Couper les voies avant les ALDO en arrêt prévu. En défaut brutal, relever courant et tension simultanément et obtenir la limite constructeur. L’ADC logiciel ne garantit pas cette protection.

## Intégration et coût

[Budget des deux voies](budget.csv) sur la base H60, prix composants seuls du [relevé JLCPCB](catalogue.csv). Le 16C supprime deux CT et économise 29,51 mm² de rectangles réservés, passant de 114 poses et 48 codes à 112 et 47. Coût de 0,360 à 0,768 USD contre 0,349 à 0,749 USD pour le 17 à 330 pF. Le 16B coûte moins mais augmente fortement le pic. Les deux familles consomment typiquement 10 nA par voie coupée et 0,5 µA à vide en marche. Aucun gain significatif attendu sur les deux heures. Conserver les rappels externes de 10 kΩ et la décharge active.

[Schéma du coupon](Rails.pdf) KiCad à quatre couches, six 0402 et deux YFP au pas de 0,4 mm. ERC et parité sans erreur. Au jeu de 0,15 mm, zéro violation géométrique et 13 connexions à réaliser. À 0,20 mm, huit violations pour 0,17 mm réel. Confirmer ENIG, pastilles de 0,23 mm, pochoir et inspection X avec JLCPCB avant de retenir le 16C. Voir [fabrication](https://jlcpcb.com/capabilities/pcb-capabilities/) et [assemblage](https://jlcpcb.com/capabilities/pcb-assembly-capabilities). La surface gagnée dépendra du routage.

## Reproduction

Exécuter generer.py, demarrage.py, sequence.py et ct.py avec Python 3, lancer les cinq fichiers cir sous LTspice 26.2.1, puis controle.py et budget.py. Comparer à verification.txt. Les écarts maximaux du contrôle analytique du retour sont de 0,653 mA et 0,339 nC.
