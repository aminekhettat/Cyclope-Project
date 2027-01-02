# H278 · Perte du 3,3 V et de la commande de U153

**Réserve H280.** Le [contrôle des charges de reprise](../280-commande/Transfert.csv) montre que le modèle TI fournit davantage de charge en sortie qu’il n’en prélève à l’entrée dans deux cas. Ne pas dimensionner les protections sur les courants de la macro.

**Conserver D481 et maintenir l’interdiction de redémarrage automatique.** Avec la diode intacte, aucun des 18 scénarios simulés ne dépasse la limite inverse de U153. Sa mise en court-circuit produit six dépassements sur six. C155 peut garder 2,86 V alors que DVDD est déjà déchargée. La confirmation d’arrêt des trois sorties ne prouve donc pas que la réserve amont du cœur est vide.

## Circuit et hypothèses

Le [banc LTspice](Perte.cir) fait tomber simultanément le 3,094 V et EN_CORE après 1 ms de fonctionnement. L’entrée est reliée à V33 par D481, la sortie à la caméra par J2.15 avec retour J2.10. La commande reproduit la rampe imposée, sans modéliser les états de U301 quand son alimentation disparaît. Il s’agit d’un essai du cœur seul. Les commandes SCCB, les deux autres régulateurs caméra, les injections du capteur et le retour effectif de la source ne sont pas simulés.

Le [générateur](generer.py) utilise les matrices [H232](../232-courant/README.md) en cuivre J à 70 °C. Aller V33 et retour U153 vers U3 valent ensemble 220,36 mΩ. VIN_D ajoute 14,39 mΩ. De U153 vers le module, 358,21 mΩ incluent le retour de masse différentiel, les 47,07 mΩ de nappe et la voie DVDD. Le couplage résistif entre entrée et sortie par la masse, les inductances et les autres charges ne sont pas inclus. V2 ne change ici que la capacité de sortie. Les capacités sont regroupées localement, avec le condensateur du module séparé.

Les [24 points](Conditions.csv) combinent quatre profils et deux cartes avec trois couples C155 / charge. Le module ajoute 1 µF. C155 vaut 0,47 ou 1 µF. La charge vaut 10 kΩ ou 18,75 Ω, soit environ 80 mA à 1,5 V. Profil rapide en 2 µs et lent en 200 µs, avec 10 µA de fuite ajoutée sur VIN_D. Le troisième profil impose 300 µA au même point, en 2 µs. Cette fuite va à la masse et ne traverse pas D481. Le quatrième ajoute 10 mΩ en parallèle avec D481 avant la chute de 2 µs. Il représente une défaillance préexistante. Les résistances et les fuites sont des hypothèses de sensibilité.

Le [TLV755P de TI, pages 4 et 17–18](https://www.ti.com/lit/ds/symlink/tlv755p.pdf#page=4) spécifie VIN à partir de 1,45 V en fonctionnement et VOUT au maximum à la plus faible valeur entre VIN + 0,3 V et 6 V. La protection de la figure 7-3 relie la sortie à l’entrée. D481 se trouve en série en amont et agit en maintenant la charge de C155. Ne pas lui attribuer la fonction d’un écrêteur local entre les deux broches de U153.

## Résultats

[192 mesures](Mesures.csv) dans le [journal LTspice](Perte.txt). Temps depuis le début de la chute jusqu’au premier passage à 90 mV côté module. VIN final est lu 3,99 ms après le début du défaut. Les extrema peuvent correspondre à des cas distincts.

| Profil | Plus grand VOUT − VIN local | Temps vers 90 mV | VIN final |
|---|---:|---:|---:|
| Rapide | −1,075 V | 97 à 1 005 µs | 2,496 à 2,862 V |
| Lent | −0,349 V | 178 à 1 170 µs | 1,220 à 2,839 V |
| Fuite accrue | −0,757 V | 97 à 1 005 µs | 0,763 à 1,782 V |
| Court-circuit D481 | +1,200 V | 90 à 928 µs | proche de zéro |

À 10 kΩ et C155 de 1 µF en chute rapide, le cœur franchit 90 mV en 704 µs sur H227 et 1 005 µs sur V2. C155 reste proche de 2,86 V dans les deux cas. Vérifier la commande EN_CORE pendant le retour du 3,3 V et l’absence de remontée de DVDD avant autorisation. Ne pas créditer cette réserve pour une remise en route.

## Premier dépassement et courant inverse

Dans les six cas de court-circuit, [VIN franchit 1,45 V](Passage.csv) après 1,23 à 1,35 µs. Le dépassement de 0,3 V entre la sortie et l’entrée apparaît plus tard, entre 1,65 et 1,78 µs. La macro TI est déjà hors domaine à cet instant. Elle signale le besoin de protection sans donner une valeur garantie du courant ni du seuil de dommage.

Le [calcul RC](Court.csv) de C155 seul donne 0,727 et 1,546 A à la fin de la rampe de 2 µs avec les capacités respectives de 0,47 et 1 µF. Il suppose une source qui absorbe le courant, un condensateur initialement à 3,094 V et une résistance totale de 274,75 mΩ, ESR comprise. Le rapport entre la tension initiale et cette résistance est multiplié par τ/T × (1 − exp(−T/τ)). Au pic de retour total, la contribution de C155 issue de la trace diffère de moins de 2,5 % du calcul RC. Les 1,37 à 2,26 A du port V33 incluent aussi la macro et ne doivent pas être attribués à C155 seul. Aucune tenue de D481 à ces courants n’est déduite du défaut qui la court-circuite.

Les [96 budgets](Maintien.csv) évaluent séparément le courant total moyen soutenable par C155 entre 2,60 et 1,45 V si la décharge de DVDD reste active. Avec 0,47 µF, une décharge de 240 Ω, 1 µF externe, 100 µA injectés sur DVDD et 200 µs de délai, on obtient 302 µA sur H227 et 219 µA sur V2. Vérifier le cumul de toutes les sorties de charge de C155 à chaque instant. Une moyenne sur l’intervalle complet ne suffit pas en présence d’une impulsion.

## Limites et contrôle

Le modèle transitoire TI TLV75515P du projet est contrôlé par empreinte. Il ne couvre ni le courant de repos ni les effets de température. Le modèle de diode approché de [H48](../48-veille/amontH48.cir) prédit environ 90 nA en inverse à 27 °C. La [fiche Nexperia RB521S30, tableau 7](https://assets.nexperia.com/documents/data-sheet/RB521S30.pdf#page=4) donne 2,5 µA typiques et 30 µA au maximum à 10 V et 25 °C. Ces conditions diffèrent de l’application. Mesurer la fuite sous 3 V à chaud, la forme réelle de V33, EN_CORE et les deux côtés de U153. Vérifier la perte de décharge active et le réarmement face à la [logique H277](../277-rearmement/README.md). [AMDEC](AMDEC.csv) ouverte.

Les 7 729 points sur 5 ms sont [archivés localement](Perte-archive.csv) hors Git. Les [72 recoupements](Brut.csv) portent sur la tension avant défaut, le maximum différentiel et le courant de retour maximal pour chaque cas. Ils vérifient la lecture du même calcul. Les essais sous environnement jetable à basse priorité utilisent les commandes suivantes.

```bash
python3 cpu.py generation python3 generer.py
python3 cpu.py limites python3 limites.py
python3 lancer.py
python3 cpu.py archivebrute python3 lecture_brute.py
python3 cpu.py recoupe python3 verifier.py
```

Le lanceur préserve un journal déjà calculé. Pour conserver une nouvelle trace dans un dossier de reproduction vierge, démarrer pendant le calcul `python3 lecture.py archive python3 archive.py CHEMIN/Perte.raw` sur le fichier temporaire de ce calcul. Le lecteur attend le dernier pas. La première extension de lecture comportait une indentation incorrecte, corrigée avant relecture intégrale. [Journal CPU](ChargeCPU.csv), [simulation](ChargePerte.csv), [archivage](ChargeLecture.csv). La génération, admise après 5 s à 43,96 %, a fini en 244 ms avec une mesure globale de 84 % sur ce court intervalle. Le lanceur a différé deux fois le calcul suivant.
