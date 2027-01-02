# H284 · Peut-on supprimer les deux vias de la prise de tension de U3 ?

**La prise directe ne passe pas à implantation et routage voisins constants.** Ne pas réduire les isolements. Étudier une redondance locale des liaisons verticales avant d’envisager de déplacer le pont. Cette mesure ne couvre ni R9 ouvert ni la rupture d’une piste commune.

## Danger en défaut simple

[H282](../282-partage/Coupures.csv) sépare deux pannes. Si seul le via de R9 s’ouvre, U4 reste sur le rail. Avec R10 intact de 49,9 kΩ et un courant de polarisation de 100 nA comme en H272, la contribution à FB atteint seulement 4,99 mV pour une référence nominale de 500 mV. Une saturation de la commande est plausible. La [protection interne TI §9.3.9 et p.6](https://www.ti.com/lit/ds/symlink/tps63802.pdf) détecte la sortie à 5,5–5,9 V. Même son seuil le plus bas dépasse de 1,9 V la [limite absolue du WROOM p.27](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf). Le reset de l’ESP ne protège pas sa broche d’alimentation. Si seul le via commun s’ouvre, U4 est déconnecté de U3 et le risque porte d’abord sur C8, C9 et la sortie locale.

[Charge.csv](Charge.csv) applique t = C ΔV / I pour un excédent **net** constant. De 3,30 à 3,60 V avec 0,50 A et les huit capacités effectives H283 de 38,2 µF, il suffit de 11,46 µC, soit 22,92 µs. Avec C8 et C9 seuls, 11,05 µF, le même écart demande 6,63 µs. Dans ce dernier cas 3,60 V sert uniquement de repère. Le tableau balaie 0,5 à 2 fois ces capacités et deux tensions initiales. L’impédance répartie, les autres capacités, la commande interne et le courant dépendant de V restent inconnus. Ces délais illustrent la sensibilité et ne garantissent aucun délai d’intervention du firmware.

## Vérification de la place

[Positions KiCad](Positions.txt) en mm sur copie temporaire. [Passage](passage.py) dilate les pistes, vias et pastilles hors V33 sur F.Cu puis cherche la composante libre contenant le centre de R9.1. Le calcul ignore volontairement zones, courtyards, contraintes angulaires et perçages propres au réseau pour majorer la liberté. La classe impose 0,15 mm d’isolement plus un demi-tracé. Pour 0,18 mm, rayon 0,240 mm. Même pour le minimum de 0,130 mm, le rayon est de 0,215 mm. À 0,200 mm, hypothèse encore plus permissive, l’îlot libre reste fermé à plus de 3,81 mm du cadre et séparé des trois cibles. Aucun détour extérieur ne résout ce cas. Le [balayage](Passage.csv) teste aussi le retrait virtuel des obstacles d’un seul réseau à la fois au rayon 0,240 mm. Aucun ne donne accès à U3.6, C8.1 ou C9.1. Les petits rayons sont des bornes géométriques hors règles.

## Conséquence d’une éventuelle prise locale

Dans les [680 lignes](Local.csv) de H272 on retranche la chute positive de la prise haute à la sortie et aux charges en gardant les retours inchangés. Le pont consomme environ 10 µA. Sa nouvelle piste est idéalisée. Pour R9 actuelle et cas filtrés sur maille fine, la [garde de reset](Synthese.csv) passe de 48,71 à 38,56 mV sous J et de 47,61 à 40,57 mV sous P. Tous scénarios confondus elle reste supérieure à 35,46 mV en PWM statique. Recalculer sur le cuivre réel avant décision, notamment au démarrage et en économie d’énergie.

Reproduire depuis ce dossier sous surveillance avec les commandes suivantes.

```bash
python3 cpu.py implantation python3 implantation.py | grep -E '^(FB|PG_MR|R9|C8|U3|V33)' >Positions.txt
python3 cpu.py passage python3 passage.py
python3 lecture.py marges python3 marges.py
```

H227 inchangée. Aucune validation de fabrication. [AMDEC](AMDEC.csv).
