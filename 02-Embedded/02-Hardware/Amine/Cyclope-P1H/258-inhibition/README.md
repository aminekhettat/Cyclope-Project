# H258 · Sensibilité de ESP_EN et tenue de DOVDD

**Conserver H227 comme témoin.** Le couplage étudié peut réduire les marges de ESP_EN. La chaîne complète entre un front parasite et une coupure caméra reste à mesurer. Les trois études séparent le couplage estimé, la tension de commande simulée et la coupure de puissance imposée.

## 1. Géométrie et capacité mutuelle estimée

Le [contrôle des cartes](Cartes.csv) retrouve les mêmes 544 segments sur les réseaux sélectionnés de H227, V1 et V2. Les [15 voisinages](Sections.csv) recoupent les distances et longueurs de [H257](../257-reset/Voisins.csv) à 1 nm près sur les données numériques. Cette précision ne décrit pas la fabrication. L’étude retient les signaux numériques choisis sur la même couche à moins de 0,30 mm. Elle assimile chaque voisinage à deux pistes parallèles à leur jeu minimal sur toute la longueur, y compris les croisements.

| Victime et voisins | Plan proche, pF | Plan éloigné, pF |
|---|---:|---:|
| PG_MR avec RUN, CLR2_N et PWDN | 0,105 | 0,241 |
| ESP_EN avec RUN | 0,279 | 0,557 |
| ESP_EN avec GPIO12 | 0,247 | 0,441 |
| ESP_EN avec MCLK_ESP | 0,036 | 0,042 |
| ESP_EN avec RUN, GPIO12 et CLR2_N | 0,616 | 1,203 |
| ESP_EN avec les 12 sections retenues | 0,726 | 1,394 |

Le [solveur électrostatique](champs.py) divise les contours en panneaux, applique la méthode des images pour le plan conducteur et extrait la capacité mutuelle par inversion de la matrice des potentiels. L’intégrale singulière sur chaque panneau est traitée analytiquement. Contrôles de symétrie, de positivité et de [convergence](Capacites.csv). La variation maximale entre 24 et 48 panneaux par grande face vaut 0,105 % au plus. Sur un [cylindre au-dessus du plan](Cylindre.csv), l’écart à la solution analytique descend à 0,024 % au plus.

Les scénarios utilisent 35 et 18 µm de cuivre. Le premier place un plan idéal à 0,13 mm avec une permittivité relative de 4. Le second suppose 0,13 mm pour F.Cu, 0,74 mm pour In2 et 0,87 mm pour B.Cu, avec une permittivité relative de 4,6. Ce sont des sensibilités dérivées des cotes [H233](../233-boucles/README.md). Ni le plan ni le diélectrique homogène ne sont confirmés. Le [total](Total.csv) additionne les paires isolées. Les effets d’écran, les extrémités, les vias, les pastilles, les plans découpés, les boucles inductives et les autres couches empêchent d’en faire une borne garantie. Le scénario PG_MR reste inférieur aux 1,758 pF critiques de H257 sous ses hypothèses.

## 2. Injection sur la sortie active de U81

Le [banc LTspice](Inhibition.cir) superpose un front de 3,6 V en 0,5 ou 5 ns à la commande. Hypothèses de résistance dynamique de sortie de 50 ou 1 200 Ω, charge de 5 ou 20 pF et R14 de 100 kΩ. Les fronts cumulés dans le même sens constituent un stress artificiel. Le [journal](Inhibition.txt) donne 96 mesures sur 48 cas. Le recoupement par réponse RC à une rampe donne moins de 33 µV d’écart. Les durées incluent le retour exponentiel au-delà de la fenêtre LTspice.

À V33 = 3,16 V, les niveaux de référence de départ sont 2,528 et 0,300 V. Le [MAX811T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf#page=3) donne 0,8 VCC à 500 µA et 0,3 V à 1,2 mA dans ses conditions d’essai. La valeur basse est reprise du point VTH minimal. Ce modèle ne reproduit pas l’étage actif. Le [WROOM](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf#page=28) donne 0,75 VDD et 0,25 VDD pour EN, soit 2,370 et 0,790 V au même potentiel. Les rebonds de masse entre ports restent à ajouter.

| [Cas](Perturbations.csv) | Pic absolu | Sorties de plage haute / 16 | Sorties de plage basse / 16 |
|---|---:|---:|---:|
| RUN seul | 348 mV | 4 | 0 |
| Trois commandes | 675 mV | 9 | 2 |
| Ensemble retenu | 760 mV | 9 | 2 |

Le minimum sous commande haute atteint 1,768 V. La perturbation ne force jamais EN dans sa plage basse garantie. Le maximum sous commande basse atteint 1,060 V. Une sortie de plage ne prouve aucun changement d’état. Les [seuils de U301](https://www.ti.com/lit/ds/symlink/sn74hcs08.pdf#page=5) à 3,16 V et le transfert des impulsions brèves restent à établir. La durée maximale calculée hors plage haute du WROOM vaut 13,713 ns. On ne peut pas la convertir directement en durée de coupure de U151.

## 3. Coupure fictive appliquée séparément sur AL1

À 23,6 mA et au minimum IO de H245, le [calcul de charge](Maintien.csv) en J à 50 % donne 1,65 ns pour C19 seul et 26,32 ns pour toute la banque idéale H227. Ces estimations négligent l’ESR et la répartition des courants. Le [modèle RC](coupure.py) reprend donc la nappe, les matrices multicouches à chaud, les neuf capacités, le bus SCCB et les charges H236 à 24 MHz sans TX. Il change la résistance totale amont pendant l’acquittement long vers 15 µs, conserve les tensions des capacités et rétablit ensuite le canal de 175 mΩ avec le cuivre AL1. Les 24 dates de départ couvrent une période à pas arrondis. L’essai de 14 ns s’inspire du stress précédent sans présumer la réponse de U301. Les autres rails restent actifs. L’arrêt simultané, QOD, l’inductance, les courants de retour et les réactions du PMIC ne sont pas simulés.

### Marge simulée à J2 par rapport à 2,700 V

| Carte et cuivre | Sans interruption | 14 ns | 25 ns | 50 ns | 100 ns |
|---|---:|---:|---:|---:|---:|
| H227 et V1, J | +0,780 mV | +0,419 mV | +0,128 mV | −0,557 mV | −1,978 mV |
| V2, J | +0,876 mV | +0,672 mV | +0,501 mV | +0,099 mV | −0,745 mV |
| H227 et V1, P | +3,125 mV | +2,770 mV | +2,481 mV | +1,799 mV | +0,379 mV |
| V2, P | +3,218 mV | +3,016 mV | +2,851 mV | +2,457 mV | +1,620 mV |

[Synthèse](Synthese.csv) des minima locaux sur 1 µs à partir de chaque départ, à 50 % de capacité effective. Un minimum sur tout l’acquittement peut être plus bas. Les [108 lignes](Coupure.csv) couvrent chacune 24 phases. La simulation sans coupure recoupe la trajectoire continue à 10 nV près. Les [écarts](Ecarts.csv) atteignent 0,714 µV au plus entre les pas de 1/12 et 1/24 ns et 1,246 µV au plus entre les ouvertures modélisées à 1 et 10 kΩ. Le nombre de franchissements reste identique entre calculs.

En J, H227 et V1 passent sous 2,700 V sur les 24 phases à 50 ns. V2 tient de justesse, puis échoue à 100 ns. Aucun point de ce tableau ne satisfait la cible interne de 2,705 V. **Ne pas retenir la substitution de C19 sur cette seule base.** Le délai de décharge [H245](../245-cem/README.md) et les limites de la nappe restent ouverts. Mesurer ESP_EN côté U301 et WROOM avec EN_IO, AL1 et J2.14 par rapport à J2.10. Qualifier l’effet réel des fronts et la réaction de U151 avant de choisir un filtre ou un déplacement. Aucun routage modifié.

### Reproduction

Sous jetable.py à priorité basse, lancer chaque script avec `python3 cpu.py nom python3 script.py` dans cet ordre. Utiliser geometrie.py, champs.py puis inhibition.py. Le lanceur `python3 lancer.py` surveille lui-même LTspice et protège le journal. Reprendre inhibition.py puis maintien.py, coupure.py et verifier.py. Les décisions CPU et l’affinité sont conservées dans ce dossier.
