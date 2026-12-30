# F7 et F8 · Reconnaître un contact malgré un film conducteur

**Essayer ensemble [Limite](Limite.pdf) et [Flanc100](Flanc100.pdf).** Sur les cartes des lots 14 et 18, seule la voie marche change. R1 de la commande passe à [68 Ω C25131](https://jlcpcb.com/partdetail/C25131). Sur le verrou, R1 devient [330 Ω C25104](https://jlcpcb.com/partdetail/C25104) et C1 devient [100 nF C1525](https://jlcpcb.com/partdetail/C1525). Conserver le rappel EN local du lot 18. Aucun changement de cuivre.

|Simulation LTspice|Question|Conclusion|
|---|---|---|
|film21, contact21, long21 · 288 cas|Une fuite de 1,8 s peut-elle démarrer le produit au relâchement ?|À 1 kΩ, 6 départs sur 6 pour le témoin et 0 sur 6 avec 68 Ω, 330 Ω et 100 nF. À 100 Ω les six départs persistent. Un contact de 0,2 Ω commande la marche dans les six cas.|
|front21, pic21 · 144 cas|Le condensateur décharge-t-il trop de courant dans le bouton ?|La variante Court 22 Ω avec 10 nF culmine à 130 mA. Avec 68 Ω et 100 nF effectifs de 60 à 110 nF, le maximum est 43,5 mA.|
|stress21, filtre21 · 192 cas|Que transmet la liaison après la première protection ?|Sous des créneaux résiduels supposés de ±15 et ±25 V, 30 ou 100 ns, les diodes fictives de l’entrée absorbent jusqu’à 287 mA avec 68 Ω et 10 nF. Avec 100 nF le maximum tombe à 7,4 mA. L’ancienne combinaison à 1 kΩ bloque mieux ces impulsions.|

Le [contact KMR232NG](https://www.newark.com/c-k-components/kmr232ng-ulc-lfs/tactile-switch-spst-no-kmr-2-series/dp/35AH0927) est donné pour 50 mA à 32 V continus. Utiliser 50 mA comme filtre de conception et demander au fabricant la tenue en décharge capacitive. Le banc de pointe omet la capacité de la TVS et les parasites du contact. Le modèle des diodes à 0,5 V et 4 Ω est exploratoire. Les impulsions choisies ne sont pas un essai IEC. Vérifier la tension au composant et le courant vers AON dans les deux polarités, au repos puis en fonctionnement.

Le calcul statique au pire des tolérances de R1, de la ligne et du rail donne un rapport PB/AON d’au moins 0,762 à 1 kΩ, contre au plus 0,214 pour une fermeture de 10 Ω. La détection utilise un seuil simplifié de 0,4 dans LTspice. À 1 kΩ permanent la fuite peut coûter 50,57 mAh par jour sur le rail de rappel selon ce modèle. Une mise à la masse franche reste indiscernable d’un appui sur cette entrée. Une fuite sur EN contourne cette amélioration. **IN3 et ES2 restent ouverts.**

## Reproduction

Lancer python3 cartes.py pour les quatre couples ERC et DRC avec contrôle de parité. Court et Limite dérivent du lot 14, Flanc et Flanc100 du lot 18. Les résistances R2 et R3 des autres touches restent à 1 kΩ. Exécuter les sept fichiers .cir en batch LTspice, de préférence successivement, puis python3 analyser.py et python3 continu.py. Les fichiers .cir font foi. modele.py régénère les deux premières variantes de fuite uniquement.

Les [achats actualisés](achats.csv) gardent les préfixes 14T pour Limite et 14V pour Flanc100. [54 références](catalogue.csv) pour 168 positions, toutes indiquées disponibles lors de la lecture publique, estimation partielle de 15,35 à 26,09 USD dans les limites du lot 19. Pour actualiser les fiches exécuter python3 actualiser.py avec un chemin de cache neuf. Aucun stock réservé.
