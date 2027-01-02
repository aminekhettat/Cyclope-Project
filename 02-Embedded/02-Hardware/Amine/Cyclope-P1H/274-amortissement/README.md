# H274 · Pertes communes sur la banque d’entrée de U3

**Les pertes du cuivre ne suffisent pas à écarter le risque sur VIN.** Le cas H227 à 4,4 V, 50 pF et 41,77 ns d’intervalle atteint encore 6,026 V sous LTspice. Les capacités parasites, les impédances en fréquence et le front réel restent à caractériser. Conserver H227. Aucune modification du PCB ni ajout de filtre.

## Où circulent les courants

Le [maillage des cartes](ports.py) ajoute quatre ports de boucle à l’analyse H232. La source va de U1.34 à U3.10, avec retour de U3.8 à U1.41. Lors de la décharge, les trois branches vont de la pastille 1 de C7, C5 ou C6 à U3.10 et reviennent de U3.8 à la pastille 2 correspondante. Ces orientations sont identiques à celles des inductances de H248. Les [matrices](Resistance.csv) cumulent les chutes signées sur VSYS et GND. Les courants peuvent circuler en sens inverse lorsque la source recharge les capacités.

L’étude reprend le cuivre J à 70 °C, la largeur à 80 %, les épaisseurs de 30 µm externes et 14 µm internes, et la métallisation dégradée de [H232](../232-courant/README.md). V2 garde le placement de V1 et change la capacité de C7. La résistance amont hors carte vaut 90 mΩ et chaque ESR vaut 20 mΩ. La prise en compte des plages de contact comme surfaces équipotentielles déplace la résistance de source H227 de 189,56 à 187,17 mΩ. Dans le [test apparié](Paires.csv) principal, conserver la résistance de source historique au lieu de la nouvelle change le maximum de moins de 0,7 mV.

| Scénario de H227 | Maximum calculé pour 50 pF et 41,77 ns |
|---|---:|
| H273 sans pertes locales de cuivre | 6,166 V |
| Résistance propre de chaque branche, sans partage | 6,078 V |
| Matrice complète, résistance de source historique | 6,026 V |
| Matrice complète et source recalculée | 6,026 V |

Le retour de C7 sur H227 représente 16,63 mΩ sur les 22,25 mΩ de cuivre de sa boucle. Sur V1, cette boucle totalise 19,29 mΩ. Les termes communs sont du même ordre. Les ignorer déplace le pic H227 d’environ 52 mV. L’étude est résistive à courant continu pour le cuivre et conserve les inductances de H273. Les effets de peau, la proximité, les pertes diélectriques et le boîtier du régulateur restent hors modèle.

## Contrôle LTspice et énergie

Le [circuit](Cuivre.cir) place la diagonale de résistance en série avec chaque inductance. Les autres termes sont réalisés par des sources de tension commandées en courant. La résistance parallèle de 1 TΩ reprend le contrôle numérique de [H273](../273-fronts/README.md). Elle évite d’attribuer un amortissement inconnu au réseau. Les [neuf mesures](Cuivre.txt) portent sur les 100 premières ns d’une impulsion de 1,03827 A à fronts de 10 ns.

Le [bilan incrémental](Energie.csv) est référencé au repos, sans puissance continue de la source. Pour le premier cas H227, le travail de perturbation vaut 4,343 nJ. Le cuivre dissipe 0,558 nJ sur VSYS et 0,830 nJ sur GND. Les ESR dissipent 1,356 nJ et la résistance amont 0,278 nJ. Il reste 1,321 nJ dans les éléments réactifs. La seule somme des pertes propres du cuivre sur ces mêmes courants donnerait 2,050 nJ, contre 1,388 nJ en tenant compte des termes croisés. Ne pas additionner ces deux valeurs. Le résidu absolu est inférieur à 0,000001 nJ sur les neuf cas. Cette fermeture numérique ne donne aucune garantie de température ni d’autonomie.

## Grille commune à 4,40 V

Les [neuf comparaisons](Verification.csv) donnent moins de 0,036 mV d’écart entre LTspice et la propagation par exponentielle matricielle. La [synthèse](Synthese.csv) prolonge numériquement l’étude à plusieurs capacités parasites et aux deux maillages. Le plus grand écart entre maillages sur les maxima vaut 0,434 mV. La grille de H273 est reprise avec les deux formes de courant bien distinctes.

| Sollicitation | H227 | V1 | V2 |
|---|---:|---:|---:|
| Impulsion symétrique, fronts de 10 ns | 6,027 V | 5,929 V | 5,912 V |
| Impulsion symétrique, fronts de 20 ns | 5,275 V | 5,233 V | 5,145 V |
| Premier cycle, montée de 111 ns puis coupure de 5 ns | 6,175 V | 6,032 V | 6,034 V |
| Premier cycle, montée de 111 ns puis coupure de 10 ns | 5,336 V | 5,266 V | 5,213 V |

Le [balayage des intervalles](Decalage.csv) recherche les extrema sur 400 ns après sollicitation. La [montée depuis le repos](Demarrage.csv) impose la pente initiale calculée avec 470 nH et une amplitude de 1,03827 A. À 5 ns de coupure, chacun des trois modèles dépasse 6 V pour au moins quatre des six capacités éprouvées. Le résultat ne prédit pas la durée réelle du front au premier cycle. Pour la décision, mesurer le front et l’impédance au port avant de changer le placement ou la banque. La [fiche TI, page 5](https://www.ti.com/lit/ds/symlink/tps63802.pdf#page=5) limite VIN à 5,5 V en fonctionnement et 6 V en contrainte absolue.

## Reproduction

Sous environnement jetable à basse priorité, exécuter `bash suite.sh` dans une copie sans matrices puis les commandes suivantes. Le [contrôle H245](../245-cem/audit245.py) vérifie que les deux variantes utilisent les mêmes pistes, vias et pastilles. Le script de calcul réemploie le maillage de V1 pour V2.

```bash
python3 lecture.py paires python3 paires.py
python3 lancer.py
python3 lecture.py energie python3 energie.py
python3 cpu.py grille python3 bilan.py
python3 cpu.py recoupe python3 verifier.py
```

[Journal principal](ChargeCPU.csv), [LTspice](ChargeCuivre.csv) et [post-traitement](ChargeLecture.csv). Une première lecture de la grille n’avait pas chargé la fonction de premier cycle. Elle a été corrigée et la grille complète a été recalculée. La tentative de suivi du binaire en fin de calcul a rencontré le nettoyage normal du dossier temporaire. Le journal achevé et son empreinte sont contrôlés par verifier.py.
