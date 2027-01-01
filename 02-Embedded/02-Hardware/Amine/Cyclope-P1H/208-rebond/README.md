# H208 · Remontée de SYS après arrêt de l’émission

**Un réarmement automatique sur remontée de SYS peut relancer une transmission qui reproduit la chute.** Conserver le défaut et exiger une nouvelle autorisation. L’arrivée de l’USB, la fin de la charge ou une seule mesure redevenue correcte ne constituent pas une demande de démarrage.

## Cas à reproduire sur charge factice

Avec une cellule de 400 mΩ et 3,60 V à vide, SYS dépasse 3,40 V sans émission puis tombe sous 3,20 V en émission pour les 72 charges caméra. Un seuil de reprise à 3,40 V laisse donc 72 possibilités de répétition sur 72. À 140 mΩ et 3,45 V à vide, une reprise à 3,30 V en laisse 56. Ces seuils sont des hypothèses de test. Le [tableau de 720 essais](Rearmement.csv) teste la condition de répétition à profil vidéo fixe. Il ne démontre aucun redémarrage effectif du produit.

| Cellule | Remontée maximale à profil fixe | Avec changement de profil | SYS avant TX au cas extrême |
|---|---:|---:|---:|
| 140 mΩ | 139,03 mV | 145,81 mV | 3,34581 V |
| 400 mΩ | 229,46 mV | 240,45 mV | 3,44045 V |

Le [calcul](reprise.py) fixe la source à la frontière où SYS en émission vaut 3,20 V. Il calcule la tension sans émission pour chacune des [72 charges](Charges.csv) avant et après commutation. Sur les [10 368 transitions](Transitions.csv), la plus forte différence se produit entre les profils 0 et 70. Les [maxima](Bilan.csv) concernent cette frontière uniquement. Les tensions avant émission sont contrôlées par H174 sur la diagonale et aux deux maxima. Les scénarios à charge imposée sous le seuil ignorent le comportement réel du PMIC, la relaxation chimique, le découplage et la durée des pointes. Les seuils de reprise produit restent à définir avec les incertitudes de mesure et de dynamique.

## Essai à conduire avant intégration

Capturer simultanément SYS, BAT, autorisation radio, courants et rails caméra. Injecter une chute lors de l’émission et vérifier le retour à l’état sûr, puis la tenue à la remontée de SYS, au bouton bloqué, au reset et à la reconnexion USB. Exiger une nouvelle preuve de geste et une qualification de l’alimentation avant reprise. La mesure SYS doit être comparée à BAT au même instant pour éviter de confondre tension à vide et tension sous charge. Aucun essai physique réalisé.

Sous jetable.py à priorité basse, utiliser `python3 cpu.py reprise python3 reprise.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
