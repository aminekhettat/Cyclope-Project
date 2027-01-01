# H175 · Budget de résistance entre J2 et le module OV3660

**Le budget critique porte sur la masse numérique.** Le connecteur [FH12-24S-0.5SH(55)](https://www.hirose.com/product/p/CL0586-0521-0-55) est le choix actuel. Le [catalogue FH12 de Hirose, p. 2](https://www.hirose.com/en/product/document?clcode=CL0586-0819-2-98&documentid=D31648_en&documenttype=Catalog&lang=en&productname=FH12-36S-0.5SVA%2898%29&series=FH12#page=2) indique 50 mΩ maximum à 1 mA. Cette valeur ne garantit pas la résistance requise pour le trajet complet de Cyclope. Les essais ci-dessous utilisent des résistances imposées à la température de travail. Ne pas additionner une mesure de trajet complet et une seconde estimation du même contact.

## Brochage et retour partagé

Le [contrôle des 24 positions](Correspondance.csv) reprend l’hypothèse inversée de [H117](../117-module/README.md) et les [connexions de la carte](../154-chgled/connexions.csv). J2.14 correspond au 11 du module, J2.15 au 10, J2.10 au 15 et J2.23 au 2. Les fonctions coïncident selon cette convention. La référence et le sens des faces restent à contrôler physiquement avec le gabarit passif H117 avant tout essai électrique.

Au cas Capture avec acquittement distant, DOVDD transporte 12,8 mA. Si les deux masses du module sont séparées, J2.10 reprend ce courant, les 80 mA du cœur et 1,829 mA de R25. Chaque milliohm sur J2.10 coûte alors 94,6 µV sur IO, contre 12,8 µV sur J2.14. Une même résistance totale répartie autrement n’a donc pas le même effet. J2.23 transporte alors les 35 mA de l’analogique.

## Modèle

Le [calcul](nappe.py) fige les courants de chaque point [H174](../174-horloge/Grille.csv). Il introduit un lien résistif hypothétique entre AGND et DGND sur le module. Sa valeur est inconnue. La tension différentielle initiale divisée par la somme des deux retours, du lien et de la résistance différentielle de la carte donne le courant de redistribution. Cette dernière résistance vaut 13,470 mΩ à chaud selon la [matrice de masse](../174-horloge/174-GND-0.14.csv). Les effets croisés sur les deux retours sont calculés par superposition. Vérifications de conservation du courant, d’écart de potentiel et de reproduction des 288 résultats symétriques à 40 et 80 mΩ de H174. Ni inductance ni rebond de contact dans ce modèle.

Les [432 plafonds](Limites.csv) supposent les cinq branches de même résistance à chaud, contact et cuivre inclus. Ce sont les limites selon la garde IO de 2,705 V seule. La liaison idéale sert uniquement à encadrer la sensibilité. Elle ne constitue pas une instruction de raccorder les masses du capteur.

| Liaison interne | Bus au repos | Deux drains locaux | Acquittement distant |
|---|---:|---:|---:|
| Absente | 27,91 à 37,41 mΩ | 16,10 à 25,60 mΩ | 15,74 à 25,08 mΩ |
| 10 mΩ | 36,83 à 49,58 mΩ | 20,86 à 33,50 mΩ | 20,49 à 32,97 mΩ |
| Idéale | 38,24 à 51,06 mΩ | 22,04 à 34,84 mΩ | 21,69 à 34,34 mΩ |

## Conséquences pour la nappe

Dans les [10 800 points](Retours.csv), L désigne une longueur électrique hypothétique. Les 13 et 21 mm proviennent des longueurs mécaniques de [H119](../119-butee/README.md). La longueur développée du cuivre et sa section ne sont pas connues. Un ruban de cuivre de 13 mm × 0,30 mm × 35 µm donne 25,54 mΩ à 70 °C. Une ligne à longueur nulle isole la contribution du contact. Les scénarios qui combinent 50 mΩ et un ruban indépendant sont des sollicitations fictives, sans présumer de la portion de flex comprise dans la qualification Hirose.

Pour 20/10 MHz, 15 pF, activité 0,5 et émission pendant ACK, la limite à masses séparées est de 23,25 mΩ par branche. Le ruban illustratif dépasse déjà le budget de 2,29 mΩ. Avec une liaison interne de 10 mΩ, il reste 4,94 mΩ par contact. Le cas à liaison idéale transporte une partie du retour numérique par AGND. Il faut vérifier la qualité d’image avant de considérer ce partage comme favorable.

## Contrôle électrique indépendant

[Six réseaux LTspice au même point de charge](Masse.cir) reproduisent l’acquittement sous 20/10 MHz et radio, avec les courants de rappel imposés. Les sources constantes isolent le partage de courant. Dans deux cas à liaison de 10 mΩ et retour analogique de 20 mΩ, les branches IO et DGND totalisent ensemble 60 mΩ. Mettre 50 mΩ sur le retour numérique et 10 mΩ sur IO donne 2,705022 V. Permuter ces deux résistances donne 2,705994 V. L’écart de 0,972 mV justifie le contrôle séparé des branches.

Les [118 instants extraits](Traces.csv) atteignent la fin demandée de 2 µs. Les 1 416 comparaisons entre valeurs brutes et modèle analytique s’accordent à moins de 5 nV, dans la résolution d’arrondi du CSV. [Contrôle au dernier point](Brut.csv). Cette précision numérique ne vaut pas précision physique. Le processus LTspice n’avait pas finalisé le journal lors de cette extraction. Les directives de mesure à 1 µs ne sont donc pas la source de ces résultats.

Exécuter `bash suite.sh` sous jetable.py à priorité basse pour recalculer la grille, reconstruire le circuit et contrôler les traces par empreinte du circuit. La procédure ne relance pas LTspice. [Extraction brute](brut.py) sur un fichier Masse.raw avec son circuit dans le même dossier. [Lanceur](lancer.py) et [lecture optionnelle du journal](controle.py) pour un nouveau lot séparé. Les fichiers de charge active sont à conserver jusqu’à clôture du processus.

## Décision pour le banc

1. Obtenir du fournisseur le plan coté des pistes de puissance, l’empilage et la liaison interne des masses, ainsi que la convention de mesure de la résistance de contact.
2. Sur un coupon passif représentatif uniquement après autorisation, mesurer en quatre fils la résistance de chaque trajet entre la pastille et l’extrémité correspondante. Séparer cuivre et contact par un témoin de même géométrie. Contrôler à froid, à chaud et après essais mécaniques.
3. Rejouer avec les valeurs individuelles de J2.10, 14, 15, 21 et 23. Contrôler séparément la marge absolue de chaque alimentation et le bruit entre les masses. Aucun gel du connecteur ou de la nappe sur ces seules hypothèses. [AMDEC](AMDEC.csv) ouverte.
