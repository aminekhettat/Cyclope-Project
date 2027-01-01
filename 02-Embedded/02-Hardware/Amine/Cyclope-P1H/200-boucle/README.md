# H200 · Boucle de découplage du cœur entre C18 et J2

**Le renfort H198 réduit la résistance de la boucle locale de 2,43 % à 20 °C.** Le gain de 32,7 % obtenu de U153 vers J2 concerne le régime établi. Le découplage local ne bénéficie que des portions qui ne sont pas communes à ses deux trajets.

## Vérification de la résistance

Le [calcul direct](boucle.py) injecte un courant de normalisation entre C18.1 et J2.15, puis de J2.10 à C18.2 pour le retour. Les autres ports restent à courant externe nul. La seconde méthode reprend les matrices de [H194](../194-reservoir/README.md) et [H198](../198-coeur/README.md) et calcule Zii + Zjj − Zij − Zji. Les méthodes emploient le même solveur et la même géométrie. L’accord à moins de 0,00001 mΩ contrôle la combinaison des ports. Il ne valide ni le cuivre fabriqué ni les impédances haute fréquence.

| Trajet à 20 °C | H179 | H198 |
|---|---:|---:|
| DVDD, maille de 40 µm | [43,684 mΩ](H179-DVDD-0.04.csv) | [42,440 mΩ](H198-DVDD-0.04.csv) |
| DVDD, maille de 20 µm | [43,705 mΩ](H179-DVDD-0.02.csv) | [42,462 mΩ](H198-DVDD-0.02.csv) |
| Retour identique, maille de 140 µm | 7,355 mΩ | [7,355 mΩ](H198-GND-0.14.csv) |
| **Boucle carte** | **51,060 mΩ** | **49,817 mΩ** |

Le retour utilise le plan de masse conservé. Les [résultats par liaison](Boucles.csv) séparent le connecteur et la nappe de la carte. Leurs résistances sont imposées à 25 °C puis corrigées à 70 °C sous l’hypothèse cuivre. Les résistances de la carte utilisent 20 °C comme référence.

## Sensibilité à un appel rapide

Le [calcul de sensibilité](sensibilite.py) suppose que C18 fournit seul une augmentation linéaire de 20 mA, depuis les 80 mA du modèle de capture jusqu’à 100 mA. Il s’agit d’un cas de calcul. À la fin de la rampe, juste avant le changement de pente, la baisse est la somme de ΔI × R, ΔI × durée / (2 C) et L × ΔI / durée. R comprend uniquement le trajet de l’incrément et l’ESR. Le point de départ inclut déjà la chute en service. Les 72 lignes du [balayage](Rampe.csv) n’incluent ni résonance, ni partage avec C156 ou le module, ni réponse de U153. Elles ne constituent pas une enveloppe garantie.

Exemple à 40 mΩ de boucle externe, capacité effective de 50 nF, ESR de 50 mΩ et montée en 5 ns. Avec 5 nH imposés au total, la marge à 1,430 V vaut −3,69 mV sur H179 et +1,25 mV sur H198. La part résistive de la rampe ne gagne que 0,030 mV. L’essentiel du gain provient du niveau initial. À 10 nH les deux cartes sortent de la garde. Les inductances et les fronts sont hypothétiques.

**Décision.** Conserver C18. Obtenir l’empilage réel, la nappe, la capacité effective et l’impédance du module. Vérifier les tensions au module et aux bornes de C18 sur un banc autorisé. Les deux franchissements supplémentaires de H198 en défaut de régulateur restent ouverts. [AMDEC](AMDEC.csv).

Depuis ce répertoire, sous jetable.py à priorité basse, utiliser `bash suite.sh` puis `python3 cpu.py rampe python3 sensibilite.py`. [Journal CPU](ChargeCPU.csv).
