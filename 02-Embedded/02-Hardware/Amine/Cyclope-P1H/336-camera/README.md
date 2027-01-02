# H336 · Marge DOVDD au module caméra sur H333

Le modèle de [H236](../236-marge-io/README.md) est rejoué sur les matrices H334. Le profil de travail J de la cible suppose 14 µm de cuivre interne avant la sensibilité de largeur. P conserve le témoin de cuivre interne plus épais. Ref sert à vérifier la reproductibilité du banc d’origine. La garde de 2,705 V inclut 5 mV de réserve interne par rapport à 2,700 V.

Les essais RC superposent la charge vidéo à 24 MHz et un acquittement SCCB. L’horloge de 24 MHz est celle de la caméra. Les scénarios avec et sans émission radio ont les mêmes hypothèses de charge que H236. Les commandes et la résistance des interrupteurs demeurent des hypothèses. Les fichiers de simulation générés sont des entrées pour LTspice. Les analyses RC locales et leur convergence numérique ne valent ni exécution LTspice ni qualification du composant réel.

Le calcul continu `rails.py` reprend les seuils de travail de H232 et la simultanéité de H236. Le courant de la branche DOVDD est de 12,8 mA au module, le cœur demande 80 mA et l’analogique 35 mA. Les traducteurs et résistances de rappel sont ajoutés selon l’état de l’acquittement. Le retour de nappe du cœur est commun avec celui des entrées-sorties. Le retour analogique est distinct. Chaque branche de nappe est modélisée à 20 mΩ avant correction thermique. La chute de 450 mV avant le régulateur du cœur et la réserve de 500 mV à son entrée sont des hypothèses défavorables. Les 40 résultats attendus incluent quatre combinaisons par hypothèse de cuivre et cinq points de contrôle. Les seuils de travail ne remplacent pas la spécification signée du module.

## Tensions calculées sur H333

À 70 °C dans le scénario J avec XCLK et PCLK chacun à 24 MHz, sans émission radio, la branche AL1 débite 23,60 mA pendant l’acquittement. Pendant les 40 ms de capture de [H334](../334-cuivre/README.md), les autres charges IO sont au contraire forfaitisées à 18 mA, pour 30,8 mA au total. Ces deux sollicitations expliquent les différences de marge. Les modèles ne représentent pas les pointes de programmation du PMIC, les dispersions du capteur ni toutes les charges de mesure amont.

| Mesure locale | Sans ACK | Avec ACK | Garde avec ACK |
|---|---:|---:|---:|
| WROOM | 3,07525 V | 3,07525 V | +75,25 mV |
| Entrée de U153 | 2,61519 V | 2,61519 V | +645,19 mV |
| DOVDD | 2,70279 V | 2,70113 V | −3,87 mV |
| AVDD | 2,68907 V | 2,68907 V | +84,07 mV |
| DVDD | 1,44111 V | 1,44106 V | +11,06 mV |

[Les 40 points](Rails.csv) et le [détail des chutes](Chutes.csv) distinguent la masse de la logique et celle du module. À l’acquittement, la nappe et son retour numérique absorbent 2,53 mV. U151 absorbe 4,13 mV et AL1 5,78 mV. Le minimum continu de la logique est déjà 0,48 mV sous la garde.

Le [modèle RC](Essais.csv) donne un minimum de 2,700842 V au module, soit −4,158 mV face à la cible, et de 2,703861 V sur la logique avec 50 % de capacité. Doubler la résolution temporelle ne déplace le résultat que de moins de 0,001 µV. Rétablir 100 % de la [capacité](Decouplage.csv) ne récupère que 0,137 mV au module. Même un interrupteur idéal laisse un déficit de 0,041 mV dans le cas sans émission. Cette dernière valeur est trop petite pour être distinguée physiquement avec le modèle. Elle exclut de promettre une marge robuste par simple substitution de U151.

La [fiche OV3660, tableau 8-3](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf#page=154) indique 1,71 à 3,0 V pour l’alimentation IO du capteur. Les 70 °C du calcul concernent le cuivre. Le tableau indique une jonction strictement sous 70 °C et ne donne pas de garantie à cette limite. Le seuil de 2,705 V est une exigence de travail de l’ensemble. Pour toute hausse de consigne, inclure la précision réelle de l’AXP, le démarrage sans charge et les surtensions au relâchement. Aucun changement de consigne n’est appliqué.

Rejouer avec `bash recalcul.sh` sous jetable.py à priorité basse. Les [entrées J](CaptureJ.cir) et [P](CaptureP.cir) sont générées avec les matrices H334. [Journal CPU](ChargeCPU.csv).

Les [seuils de résistance](Seuils.csv) placent la dernière valeur entière admissible de AL1 + U151 à 243 mΩ à chaud, avec 20 mΩ par branche avant correction thermique. AL1 seul atteint 245,07 mΩ. Avec 10 mΩ par branche, la dernière valeur passe à 297 mΩ. Il resterait 51,93 mΩ pour U151 avant incertitudes. Cette condition vaut uniquement pour le banc RC avec ACK. Elle ne solde pas le plateau de H334.
