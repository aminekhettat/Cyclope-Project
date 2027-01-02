# H262 · Tenue de la pointe caméra sur AL1

**Conserver les capacités de H227.** Dans le scénario J à 70 °C avec U151 à 175 mΩ, porter la capacité aval de 1,6 à 2,5 µF repousse le passage sous 2,700 V de 0,378 à 0,564 µs. Une pointe de 100 µs reste hors budget. Le courant de 100 mA est une hypothèse simultanée de [H261](../261-bilan/README.md) à confirmer sur AL1. Il inclut 60 mA vers la caméra et 40 mA de charges auxiliaires.

## Hypothèses et portée

À partir de 2,716 V à vide, la charge passe de zéro à 100 mA. C151 de 1 µF reste en amont de U151. Tous les condensateurs aval sont regroupés et initialement chargés. Leur capacité est nominale, sans ESR ni ESL. La masse, DOVDD après l’interrupteur et la nappe sont idéales. Le calcul exclut les autres charges et la dynamique de régulation. Les résistances de piste à chaud de 246,65 et 149,79 mΩ proviennent de [H261](../261-bilan/Reseaux.csv). Les 31 mΩ reprennent le candidat [H253](../253-interrupteur/README.md). Aucune substitution n’est autorisée par cet essai.

| Cuivre et interrupteur | Courant continu maximal pour 2,705 V | Marge à 100 µs face à 2,700 V | Passage sous 2,700 V avec 1,6 µF en aval |
|---|---:|---:|---:|
| J, 175 mΩ | 26,09 mA | −26,17 mV | 0,378 µs |
| J, idéal | 44,60 mA | −8,67 mV | 0,671 µs |
| P, 175 mΩ | 33,87 mA | −16,48 mV | 0,395 µs |
| P, idéal | 73,44 mA | +1,02 mV | Aucun |

Même P avec interrupteur idéal manque la garde de 5 mV. Sur J, à 30,8 mA pendant la capture, le seul ensemble AL1 et U151 à 175 mΩ consomme déjà 12,99 mV sur 11 mV disponibles. Les déficits complets de H261 incluent aussi les chemins omis ici. Ils ne s’additionnent pas avec ceux de ce tableau.

## Pourquoi une capacité plus grande ne suffit pas

Dans ce réseau RC passif soumis à un échelon, les deux tensions décroissent et C151 fournit une partie du courant de l’interrupteur. Tant que la chute aval reste sous ΔV, le courant fourni par la source est au plus ΔV / (R_AL1 + R_U151). Chaque condensateur peut libérer au plus C × ΔV. La capacité totale nécessaire est donc au moins T × max(0, I − ΔV / R) / ΔV. Pour 100 µs en J avec 175 mΩ, il faudrait au minimum 387,84 µF pour 2,700 V et 671,93 µF pour 2,705 V. Ces bornes nécessaires ne garantissent pas la tenue. Elles excluent une correction par les 0,9 µF de V2, qui ralentissent déjà la décharge selon [H245](../245-cem/README.md).

Le [calcul](pointe.py) résout les deux pôles RC avec pente initiale I / C_aval. Pour le court-circuit idéal entre les condensateurs il utilise un seul pôle. Les [seuils](Seuils.csv) donnent le premier franchissement pour un échelon instantané. Une case vide signifie que la limite tient dans ce modèle. Le [banc LTspice](Pointe.cir) impose une rampe de 100 ps centrée sur l’origine de comparaison. Il contrôle les tensions à 0,1, 1, 5 et 100 µs pour douze combinaisons. Les temps de franchissement sont analytiques.

Le [journal LTspice](Pointe.txt) et la [comparaison](Verification.csv) donnent un écart absolu maximal de 0,543 µV après arrondi supérieur sur 48 valeurs. Ce contrôle vérifie la résolution du modèle RC. Il ne valide ni le courant supposé ni le comportement réel de l’AXP.

## Décision de vérification

Mesurer séparément la durée de recouvrement des charges et le minimum réel en sortie de l’AXP puis aux deux côtés de U151 et au capteur, masses locales comprises. Pour 100 mA établis, le budget total serait de 110 mΩ avec garde ou 160 mΩ sans garde. Ne pas relever la consigne tant que le maximum admissible au capteur, les tolérances, le démarrage et le défaut de séquence ne sont pas qualifiés. Aucune modification du schéma ou du PCB.

Reproduction à priorité basse dans un environnement jetable avec les contrôleurs CPU intégrés.

```bash
python3 cpu.py calcul python3 pointe.py
python3 lancer.py
python3 cpu.py verification python3 pointe.py --check
```
