# H188 · La résistance de boucle suffit-elle à réceptionner la nappe ?

**Non.** Garder les cinq mesures individuelles proposées dans [H177](../177-reception/README.md). À 40 mΩ de boucle, le même modèle de caméra peut passer au-dessus de la garde de 2,705 V ou descendre en dessous. La répartition entre l’aller et le retour explique cet écart.

## Hypothèses et portée

Le [calcul](contact.py) reprend le point extrême de [H186](../186-r95/README.md) à 24 MHz, 30 pF externes sur XCLK, capacité de découplage réduite de moitié, R95 maintenue à 1 kΩ et radio au repos. Les résistances en mΩ sont les sommes par branche connecteur plus nappe à 25 °C. Le calcul à 70 °C leur applique le facteur de cuivre 1,17685, hypothèse à vérifier pour les contacts. La [correspondance de J2](../175-nappe/Correspondance.csv) suppose l’orientation du module H117. Les masses sont séparées dans le module. Une liaison interne ou un retour parasite change la répartition des courants.

J2.14 fournit les 12,8 mA de DOVDD au module. Lors de l’acquittement, J2.10 reprend ce courant, 80 mA du cœur et le courant de SDA. La chute de masse dépend donc aussi d’une autre alimentation. Le calcul statique impose un courant de rappel. La simulation RC prend en compte la résistance du drain et la charge du bus.

## Résultat de la simulation à boucle égale

| Aller J2.14 | Retour J2.10 | Garde continue | Garde au minimum transitoire |
|---:|---:|---:|---:|
| [30 mΩ](J2-30-10.csv) | 10 mΩ | +532 µV | +181 µV |
| [20 mΩ](J2-20-20.csv) | 20 mΩ | −431 µV | −781 µV |
| [10 mΩ](J2-10-30.csv) | 30 mΩ | −1 394 µV | −1 743 µV |

À total fixé, déplacer 10 mΩ du retour vers l’aller améliore le minimum d’environ 962 µV. En conception, diminuer en priorité la résistance du retour sans augmenter celle de l’aller. Aucun de ces cas ne démontre la disponibilité industrielle de ces résistances. Vérifier également l’alimentation du cœur et la tension analogique, les fronts vidéo, les températures, le vieillissement et les vibrations. Le calcul porte ici sur DOVDD.

Avec les deux branches identiques, les [13 mΩ par branche](J2-13-13.csv) donnent +103 µV et les [14 mΩ](J2-14-14.csv) donnent −23 µV. Dans ce dernier cas la garde continue vaut encore +328 µV. Cet encadrement du point de bascule reste propre à ce modèle et à cette phase. Ne pas en faire une tolérance de commande.

## Contrôle à réception

1. Obtenir la topologie des masses et la résistance maximale par contact auprès du fournisseur. Exiger une définition des points de mesure évitant le double comptage de la nappe et du connecteur.
2. Sur un coupon autorisé, mesurer chaque trajet en quatre fils dans les deux orientations mécaniques, avant et après sollicitation. Conserver l’incertitude et la température. Aucune mesure physique n’a été faite ici.
3. Rejouer les résistances maximales compatibles avec les mesures sur chaque rail et chaque retour. Vérifier au module pendant l’acquittement et la perte d’alimentation. La grille de H177 seule ne couvre pas les transitoires.

Sous jetable.py à priorité basse, utiliser `bash suite.sh` puis `python3 cpu.py controle python3 controle.py`. Le [contrôle](controle.py) vérifie la répétition de H186, l’effet des résistances et les liens des rapports H181 à H188. [Bilan](Bilan.csv), [AMDEC](AMDEC.csv) et [journal CPU](ChargeCPU.csv).
