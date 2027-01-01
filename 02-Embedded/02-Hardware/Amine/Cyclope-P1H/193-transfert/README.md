# H193 · Défaut résistif entre entrée et sortie de U153

**Le maintien de la régulation à 1,5 V et la perte d’isolement IN–OUT sont deux défauts distincts.** Le second peut exposer le cœur à une tension supérieure à sa limite absolue dans le modèle. Aucun défaut de composant n’a été observé sur le produit. Aucune probabilité de défaillance n’est déduite des calculs.

## Limites et hypothèses

La [spécification préliminaire OV3660, tableaux 8-1 et 8-3](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf#page=153) donne 1,425 à 1,575 V en fonctionnement et 3 V en maximum absolu sur VDD-D. Confirmer la référence, la révision et l’exposition directe de J2.15 au cœur. Les protections de courant et de température du [TLV755P, section 6](https://www.ti.com/lit/ds/symlink/tlv755p.pdf#page=13) ne sont pas créditées lorsque le modèle impose une liaison résistive contournant la régulation. Les résistances de défaut sont hypothétiques.

## Si la source amont disparaît instantanément

C155 se trouve entre VIN_D et masse. C156 et C18 sont sur DVDD. Le [calcul](transfert.py) suppose que la charge de C155 reste disponible après une coupure parfaite en amont et que les charges externes sont nulles. Il répartit la charge électrique entre deux capacités concentrées à travers la résistance de défaut. La tension finale vaut (Cin × Vin + Cout × Vout) / (Cin + Cout). La constante de temps vaut R × Cin × Cout / (Cin + Cout). Le script contrôle le bilan d’énergie et la tension à chaque franchissement calculé.

Avec 1 µF à 2,89 V en entrée, 1,1 µF sur carte et 1 µF sur module à 1,5 V, un défaut de 10 Ω conduit à 1,948 V et franchit 1,575 V après 1,24 µs. Les [432 cas](Partage.csv) comprennent 108 départs à 1,5 V. Tous ces 108 cas dépassent 1,575 V avant 105 µs. Au départ à 0 V, 9 sur 108 dépassent ce seuil. Le modèle ignore la charge active du capteur, les diodes de protection et les inductances. Les temps les plus courts ne sont pas des spécifications de déclenchement.

## Si V33 est maintenu

Les [36 points continus](Maintien.csv) utilisent les trajets V33, VIN_D, DVDD et GND cœur [H182](../187-bilan/Comparaison.csv), corrigés à 25 °C, une boucle de 40 mΩ, les autres courants à zéro et un courant de cœur imposé. La [fiche Nexperia RB521S30, tableau 7](https://assets.nexperia.com/documents/data-sheet/RB521S30.pdf#page=4) fournit les chutes typiques et maximales aux quatre courants retenus à 25 °C. Le VF maximal donne ici la tension de cœur la plus basse des deux calculs. Ce n’est pas une borne haute de surtension.

À 3,30 V et 1 Ω de défaut, le calcul avec VF maximal donne 3,049 V à 1 mA et 2,757 V à 100 mA. Même à VF maximal, les 36 points sortent de la plage de fonctionnement et 14 dépassent 3 V. Ces charges fictives ne prédisent pas le courant d’un capteur en surtension. Le modèle cesse d’être prédictif hors spécification.

## Conséquence pour la conception

Le suivi logiciel de H168 et la nouvelle commande basse de H192 ne peuvent garantir la protection contre ce défaut. La perte de source ne retire pas la charge déjà présente dans C155. Toute option de protection doit être évaluée en incluant les capacités des deux côtés de la coupure et la tension locale du capteur. Aucun changement de schéma, aucun essai destructif. [AMDEC](AMDEC.csv). Rejouer sous jetable.py à priorité basse avec `python3 cpu.py transfert python3 transfert.py`. [Journal CPU](ChargeCPU.csv).
