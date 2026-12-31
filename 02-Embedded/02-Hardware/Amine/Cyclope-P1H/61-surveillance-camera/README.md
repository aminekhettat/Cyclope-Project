# H61 · Surveiller les tensions réelles et verrouiller le délai de reset caméra

**Décision.** Écarter le TPS386000 en tant que solution complète de la monocarte. Son canal 4 assure une fonction utile de temporisation conditionnée par PWDN dans le modèle. Mais aucun des trois diviseurs ne permet à la fois la détection avant la limite de service et le démarrage garanti sur toute l’enveloppe H48. Même des résistances idéales ne suffisent pas. Cette variante ajoute jusqu’à douze poses. Aucune modification du schéma produit.

[Critères](exigences.md) · [Interface matérielle et firmware](interface.md) · [AMDEC](AMDEC.csv) · [Budget](budget.csv) · [Écarts de nomenclature](delta.csv)

## Principe du banc

Le [TPS386000 de Texas Instruments](https://www.ti.com/lit/ds/symlink/tps386000.pdf), alimenté par V33, possède quatre sorties actives à zéro à drain ouvert. Les canaux 1, 2 et 3 surveillent les rails au capteur, après les interrupteurs. Leurs sorties communes tirent CLR1 de U601 vers zéro en défaut. Un rappel de 4,7 kΩ lie CLR1 à la commande du cœur afin de ne pas dépendre du délai du superviseur en cas d’arrêt commandé. Au maximum de 3,465 V, un rappel minoré de 1 % fournit au plus 0,745 mA hors autres charges. La spécification VOL à 1 mA doit encore être confrontée à la limite basse réelle de CLR.

Le canal 4 vérifie RUN haut sur SENSE4L et PWDN bas directement au capteur sur SENSE4H. RESET4 maintient le niveau bas sur la deuxième voie de U601. Une résistance de 4,7 kΩ relie ce nœud à RUN. Laisser les quatre entrées CT ouvertes pour les délais de 14 à 24 ms. La qualification de cette durée commence après disparition du dernier défaut. La largeur de 4 µs figurant dans la section 6.6 concerne un stimulus de ±5 % autour du seuil. Elle ne spécifie pas le temps de propagation maximal. La surveillance seule ne garantit pas une extinction assez rapide.

## Démarrage, impulsions et reprise

Le [bilan des scénarios](bilan.csv) compte les succès pour deux coins des modes 0 à 2 et huit du mode 3. [Résultats détaillés](sequences.csv). GPIO12 reste volontairement relâché pour exposer les faiblesses du contrôle matériel. Les entrées horloge sont sollicitées au niveau haut. Les trois sources sont imposées et le niveau du cœur est de 1,45 V. Le premier front survient normalement à 30 ms, le second à 57 ms. Aucune nouvelle commande n’est envoyée après le défaut de 60 à 62 ms.

| Mode | Montage testé | Résultat discriminant |
|---|---|---|
| 0 | Deux fronts comme H60 | Un second front après 100 µs libère RESETB |
| 1 | Filtre 47 kΩ et 100 nF sur D2 | Les deux essais rapprochés sont bloqués. PWDN et les pertes de rails restent ignorés |
| 2 | Sortie du canal 4 sur D2 | Les pertes totales de tension réinitialisent la chaîne. Un retour haut de PWDN en capture laisse RESETB haut |
| 3 | Sortie du canal 4 sur CLR2, D2 haut | Huit réussites sur huit pour le retour haut de PWDN. Huit échecs sur huit pour le creux à 2,68 V |

Le test 0 exige un démarrage et le maintien de la capture. Les tests 1, 2 et 3 injectent un second ordre à 100 µs, PWDN bloqué haut puis un premier ordre à 5 ms avant la fin de la stabilisation prescrite. Les tests 4 à 8 exigent une activation préalable puis une inhibition persistante après disparition respectivement de DOVDD, AVDD, DVDD, creux DOVDD à 2,68 V ou retrait de EN. Dans le mode 3 les trois coupures totales donnent 24 inhibitions correctes sur 24. Le test 9 exige seulement le retour de RESETB bas quand PWDN remonte. RUN et la sortie horloge peuvent rester hauts. Une inhibition globale exige encore l’arrêt du cœur. Le mode 1 n’a pas été qualifié sur un condensateur initialement chargé.

## Pourquoi le seuil est bloquant

La [fenêtre des résistances](seuils.csv) utilise la section 6.5 de la fiche TI et les minima de charge H48. Avec Rhaut et Rbas, la tension de basculement ramenée au rail vaut Vseuil × (1 + Rhaut / Rbas) + Isense × Rhaut. Calculer le seuil descendant le plus bas avec 396 mV, −25 nA et le rapport minimal. Pour la libération la plus tardive, retenir 404 mV plus 10 mV d’hystérésis, +25 nA et le rapport maximal. Le courant d’entrée donné à 420 mV est utilisé comme hypothèse sur cette plage. L’écart demeure même sans courant d’entrée.

| Rail | Limite de service | Minimum imposé en charge | Résistance haute minimale pour détecter | Maximale pour démarrer |
|---|---:|---:|---:|---:|
| DOVDD | 2,700 V | 2,710 V | 58,22 kΩ | 55,43 kΩ |
| AVDD | 2,600 V | 2,700 V | 55,69 kΩ | 55,17 kΩ |
| DVDD | 1,425 V | 1,454 V | 26,00 kΩ | 25,10 kΩ |

Tableau avec Rbas de 10 kΩ, résistances idéales. Les valeurs d’essai de 54,9 kΩ sur IO et A et de 24,3 kΩ sur D sont choisies pour l’étude des pertes franches seulement. Avec 1 % de tolérance, le seuil de reprise IO peut atteindre 2,734 V. Le cas favorable en transitoire ne couvre donc pas la fabrication. L’action prioritaire est de resserrer la plage réelle de la régulation et de garantir la marge au capteur. Ne pas abaisser le critère de 2,7 V.

## Commande d’arrêt rapide

[96 essais sur les capacités de CLR](delais.csv). Les sorties du superviseur sont supposées relâchées. Sans diode, sur 16 scénarios par charge, les trois signaux arrivent dans les temps 16 fois à 15 pF, 10 fois à 30 pF et 8 fois à 60 pF. Avec deux diodes génériques en parallèle des résistances dans le sens de décharge, les résultats deviennent 16, 14 et 12. Écarter ce contournement. Ces délais comparent les signaux aux délais de cœur de H59 et demandent confirmation avec la charge réelle.

[24 essais couplés au TLV75515P](temps.csv). À 60 pF, la logique et le cœur sont maintenant dans le même banc. Sans retard supplémentaire, la pire marge est de −271 ns à 18,75 Ω. Une résistance de 4,7 kΩ suivie d’une capacité effective de 600 pF ou 1,1 nF sur EN du régulateur, en aval du départ vers CLR1, donne au moins +5,05 µs sur les seize essais correspondants. Les autres rails sont maintenus. À faible charge le cœur peut encore atteindre 1,18 V après 49 µs. Attendre la décharge effective avant toute tentative de remise en marche.

[24 essais sur les trois rails](ordre.csv). Avec les deux TPS22917 et le TLV75515P du banc H57, l’arrêt séquencé du cœur à 12 ms, de l’analogique à 13 ms puis de IO à 14 ms donne huit succès sur huit. L’écart minimal entre décharge sous 100 mV et sortie de plage du rail suivant est de 512,874 µs. Les huit commandes simultanées et les huit chutes de sources en 200 µs échouent au double critère H57. Ce banc conserve la temporisation de l’entrée du régulateur, sans modéliser les deux bascules. La vérification est conditionnelle à la présence de sources commandables et au temps de maintien disponible.

## Coût et reproduction

Le [relevé JLCPCB](catalogue.csv) couvre les références supplémentaires. Le TPS386000RGPR C702221 est en stock lors du relevé. La version automobile C702220 est disponible également mais ses limites propres sont à requalifier. Le chiffrage utilise la version standard. Avec découplage, six résistances de pont, deux résistances de commande et la temporisation finale, le total atteint 126 poses et 51 codes contre 114 et 48 dans le scénario de départ H60. Le supplément indicatif est de 2,10 à 3,06 USD hors assemblage. Les passifs ajoutés sont des 0402. Ni implantation ni commande.

1. Exécuter python3 modele.py pour générer les variantes à partir des bancs H57 et H60. Les modèles TI de puissance sont identifiés par leurs empreintes dans [H57](../57-arret-camera/README.md).
2. Lancer les cinq fichiers .cir en mode batch sous LTspice 26.2.1, avec les .inc et les modèles associés. Les journaux archivés couvrent 60 + 80 + 96 + 24 + 24 = 284 exécutions.
3. Rejouer python3 -B controle.py, python3 seuils.py et python3 budget.py. Les fichiers CSV donnent les temps en secondes sauf indication contraire.

Le superviseur est représenté par des comparateurs et des temporisations comportementales, sans modèle constructeur compatible identifié sur la [page produit](https://www.ti.com/product/TPS386000). Les résistances de décharge des temporisateurs servent au calcul numérique. Le modèle ne garantit ni la réponse à une impulsion brève ni une durée d’assertion maximale. Le canal 4 simplifie l’hystérésis. Les seuils, charges, transistors et bascules génériques de H60 servent à la comparaison, avec avertissements LTspice sur les dimensions du modèle MOS de niveau 1 et le coefficient d’émission du modèle TI. Les résultats ne qualifient ni les courants de retour ni les limites en température ni le routage.
