# Cyclope GEN3 – Analyse système P1F

Révision du 30 décembre 2026 de Cyclope-P1/Etude.md. Périmètre du monobloc fixé sur une branche de lunettes. La variante à deux boîtiers reste une solution de repli si le poids, la température ou la radio échouent. Décision actuelle limitée au développement sur banc. Ne pas fabriquer en série, porter ou brancher la caméra sur P1E en l’état.

## Service attendu

Sur demande explicite du porteur, acquérir et transmettre une scène récente à un récepteur qui indique la perte de fraîcheur. Le porteur doit pouvoir commander le produit sans vision. L’interprétation distante, la décision de traverser et la fiabilité du réseau sont externes. L’absence de trame ne doit jamais être interprétée comme une voie libre. L’essai du service complet implique le récepteur et les utilisateurs après qualification de la sécurité physique.

Le système comprend la carte, le micrologiciel, le pack protégé, le capteur et sa nappe, la coque et la pince. Il échange de l’énergie et des données avec un chargeur ou un ordinateur, des efforts et de la chaleur avec la monture et le porteur, des images et des états avec le récepteur. L’USB fonctionne en périphérique uniquement. Une connexion de débogage ne vaut pas demande de mise en marche.

## États et priorités

1. Au montage du pack ou après perte totale d’énergie, la mémoire d’autorisation doit revenir à zéro. Exiger un relâchement puis un nouvel appui volontaire, y compris si le bouton reste coincé.
2. À l’arrêt, le domaine de veille surveille le bouton et les protections. Sans câble, mesurer le courant du pack. Avec USB, seule la recharge sûre est autorisée. Un réveil interne du gestionnaire ne doit alimenter ni processeur ni caméra. La fin de charge coupe le courant de charge. La reprise automatique sous le seuil de recharge reste soumise aux protections, sans allumage.
3. Une demande de marche valide autorise la conversion si les tensions sont bonnes. Attendre la stabilité du 3,3 V avant de libérer le reset. Si la mise en marche échoue, annuler la demande et rester à l’arrêt. Bloquer les acquisitions avant contrôle du profil d’alimentation.
4. En service, autoriser la caméra après séquencement. L’acquisition et la transmission sont inhibées sur défaut. Une perte de câble avec batterie valide ne doit pas provoquer de réinitialisation. Sans batterie, le retrait du câble entraîne l’arrêt sans reprise au retour.
5. Pour éteindre, interrompre le flux, invalider l’image distante, isoler les signaux, couper la caméra puis effacer la demande avant la chute des rails. Un défaut thermique, un défaut d’alimentation ou un arrêt forcé doit primer sur le logiciel. Pas de redémarrage après disparition du défaut.

## Écarts qui changent la conception

- Le 3,3 V de P1E dépend de la sortie ALDO4 au premier instant. Une écriture I²C de l’ESP32 arrive trop tard. Le profil de démarrage diffusé sur le forum LilyGO est une hypothèse. La fiche de C3036461 ne garantit pas les valeurs des fusibles internes.
- Un retour USB ou le franchissement de 3,3 V par le pack peut réveiller U1. Le registre 0x20 indique la cause en lecture seule. La commande PWROK seule ne mémorise pas l’intention du porteur.
- ALDO3 est directement relié au cœur caméra sur P1E. Une configuration initiale à 3,3 V exposerait une entrée prévue pour 1,425 à 1,575 V. Le capteur doit rester débranché pendant la caractérisation.
- La CAO P1 estimait 44,55 g avec un pack fictif de 22 g. Refaire masses, couple, enveloppe et température après ajout des protections. Les valeurs 45 et 55 °C du modèle thermique antérieur ne qualifient pas la coque P1F.

## Décisions à obtenir

Confirmer la référence exacte du pack 1S de 1 200 à 1 600 mAh, sa CTN, son courant admissible, sa résistance à froid et en vieillissement. Déduire le seuil de coupure sous charge de ces données. 3,2 V reste une hypothèse. Fixer le budget de veille et d’autonomie, les seuils de contact selon matériau et durée, le délai de fraîcheur, les durées des appuis et les limites mécaniques. Confirmer la variante caméra, sa tension logique et le profil usine U1 avant gel. Chaque décision ouverte bloque la qualification correspondante.

## R2 – États de défaut et reprise

À l’arrêt, le chargeur peut rester actif. Le serrage de la commande EN à zéro et la décharge des capacités sont deux opérations distinctes. À la perte de validité en service, mémoriser le défaut, inhiber l’acquisition et désarmer la conversion. Un câble, une remontée de tension ou un bouton resté enfoncé ne constituent jamais une nouvelle demande. Exiger un relâchement suivi d’un appui valide après retour à la normale. En cas de tension caméra hors fenêtre, maintenir l’interface isolée jusqu’à requalification des trois rails. Éviter la première excursion dangereuse même si le défaut est ensuite mémorisé.

## R3 – Première alimentation

Un contact déjà fermé à l’apparition de la source ne constitue jamais une intention de marche. Seul un relâchement stable observé après établissement de l’alimentation suivi d’un nouvel appui peut démarrer le système.
