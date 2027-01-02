# H242 · Paliers de charge sur H227

**Retenir 200 mA et garder 175 mA comme témoin pour un futur essai de charge seule sur port autorisé à 500 mA.** La vidéo en charge reste bloquée. La suspension de la charge ne garantit pas à elle seule le respect du courant de prise. Aucun registre écrit, aucun changement de carte, aucune autorisation de mise sous tension.

## Référence et limites

La [fiche X-Powers AXP2101 V1.4](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf) a été relue sur la copie locale dont l’empreinte correspond à [H76](../76-axp/profil.md). Les sections 6.4 et 6.7 et les registres 16h, 62h, 63h et 67h distinguent le courant d’entrée, la charge de la cellule et la terminaison. Le tableau 62h p. 48 énumère 100 à 200 mA par pas de 25 puis 300 à 1 000 mA par pas de 100. Le cas 320 mA de H232 est une charge de calcul. Ne pas l’interpréter comme un code de programmation. La valeur de démarrage dépend des eFuses. La mention de charge PWM en 6.7.1 coexiste avec la description linéaire en 6.4. Le banc conserve le modèle linéaire H232.

Les [216 cas](Courants.csv) imposent une batterie à 3,70 V et 140 mΩ, cuivre à 70 °C, facteurs 0,8 / 1 / 1,2. Ce balayage teste la sensibilité. La fiche donne ±20 % à 800 mA et 25 °C de jonction, sans garantie équivalente établie aux faibles courants. La limite d’entrée réglée à 500 mA est évaluée aux deux bornes documentées de 350 et 500 mA. **350 mA ne constitue pas un réglage disponible.** Le plafond de 1 A explore une autre hypothèse de port. L’entrée usine 16h indique 1,5 A. Aucun de ces réglages ne prouve le droit USB.

## Sélection avant essai

Les [24 comparaisons](Selection.csv) retiennent les extrêmes indépendants des deux bornes d’entrée et des trois facteurs de charge. Les colonnes de temps supposent une quantité de 1 600 mAh à restituer, au courant constant bas. Elles ne prédisent pas la durée réelle de fin de charge.

| Charge seule J | Pic de prise haut | Marge sur 264 mA | CC bas moins terminaison 125 mA | Temps restant sur 12 h après Q/I |
|---|---:|---:|---:|---:|
| 150 mA | 182,95 mA | +81,05 mA | −5 mA | −1 h 20 |
| 175 mA | 212,95 mA | +51,05 mA | +15 mA | 34 min |
| 200 mA | 242,95 mA | +21,05 mA | +35 mA | 2 h |
| 300 mA | 362,95 mA | −98,95 mA | +115 mA | 5 h 20 |

La première assertion attendait 200 mA seul. Le cas 175 mA passe aussi les cinq filtres et reste dans la sélection. À 200 mA nominal, Q/I vaut 6 à 8 h pour 1 200 à 1 600 mAh. Au facteur 0,8 il atteint 10 h pour 1 600 mAh. La [minuterie](Minuterie.csv) ne modélise ni précharge, ni décroissance CV, ni ralentissement de la minuterie sous limitation. La terminaison documentaire de 125 mA représente déjà 62,5 % du courant nominal de 200 mA. Mesurer la capacité restituée et la fin effective. Ne pas abaisser ce seuil sans spécification du pack. La terminaison dépend aussi de la tension batterie et peut être suspendue pendant la régulation d’entrée ou de température.

## Protection d’entrée et retours

Le [calcul](paliers.py) reproduit les 64 plateaux [H84](../84-vbus-axp/marges.csv) à 3 µV près pour contrôler les conventions de câble et de coupure. Il reprend ensuite les pertes simultanées H232, auxiliaires supplémentaires de 1,5 mA avant U2, résistance de U2 de 45 mΩ et cuivre USB5, VBUS et retour GND commun. Les 1,5 mA sont aussi imputés aux trois passages par excès. Le filtre conservateur de 264 mA efficaces est maintenu malgré le partage H234. La [coupe VBUS H235](../235-coupes/Coupes.csv) à 294,25 mA garde 51,30 mA pour le cas haut de 200 mA en charge seule.

Les [2 160 points de tension](Tensions.csv) appliquent aux courants H232 établis les sources 4,75 et 5,25 V et câbles 0,15 et 0,55 Ω. En charge seule J à 200 mA, la marge minimale est de 90,2 mV face à 4,36 V majorés de 3 %. En activité J, la limite à 500 mA entraîne une demande de prise de 501,5 mA et une marge d’environ −90 mV. Une tension hors marge signale une possible entrée en régulation. Le modèle ne recalcule pas la boucle du PMIC dans ce régime. Les erreurs IO de H232 restent visibles.

Même en [suspendant la charge](Suspension.csv), la crête J peut encore réclamer 501,5 mA à la prise et 161 mA d’appoint à la batterie. À la borne 350 mA elle réclame environ 322 mA d’appoint. Ne pas extrapoler à une carte vierge sans pack. Sous un droit de 100 mA, les [seuils](Seuils.csv) laissent environ 97,05 mA à la cellule en charge seule, sous le premier code positif explicitement énuméré. Une limitation indépendante doit couvrir le branchement, l’absence de pack, l’énumération et la perte d’autorisation avant intervention du logiciel.

## Vérification restante

Après arbitrage et autorisation, reprendre la [réception H84](../84-vbus-axp/reception.csv) et vérifier le profil usine, la sonde, la qualification du port, le courant total avant firmware, les transitions sous charge, la fin et la reprise sans réveil utilisateur. Mesurer la température de la cellule et les étranglements à 175 et 200 mA. Aucun résultat de ce calcul ne valide l’ESD, l’appel de courant, le blocage inverse ou la tenue thermique en charge portée.

Reproduire sous jetable.py à priorité basse par `python3 cpu.py suspension python3 paliers.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
