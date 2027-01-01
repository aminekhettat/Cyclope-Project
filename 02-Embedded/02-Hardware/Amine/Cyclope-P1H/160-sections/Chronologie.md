# H160 · Détection d’un rail caméra absent

## Cadre des essais

Douze transitoires LTspice de 94 ms prolongent le [banc de plateau](R160.cir). Le cas sans préfixe utilise une source ALDO à 2,716 V. Le préfixe c indique 2,800 V. Le [générateur](centre.py) ne change que la tension imposée et le titre. Les résistances du cuivre à 70 °C, la boucle à 94,144 mΩ, les charges et les références locales restent identiques. Les matrices ne modélisent ni les inductances de la nappe ni les retours des broches vidéo. Le modèle TI concerne le TLV75515P. U151 et U152 sont représentés par une rampe de 2 ms, une limitation à 1 A, une résistance de 175 mΩ et, sauf défaut injecté, une décharge de 150 Ω. Les caractéristiques du composant réel restent à mesurer.

| Instant | Excitation électrique | Observation |
|---|---|---|
| 2,9 ms | Avant commande IO | Ponts amont et tensions résiduelles |
| 3 et 9 ms | IO puis AV | Valeurs avant l’étape suivante à 8,9 et 14,9 ms |
| 15 ms | EN du cœur | Contrôle des trois sorties à 20,9 ms |
| 85 à 86 ms | Charge fictive du profil Fiche | Tensions différentielles avant défaut à 85,15 ms |
| 85,2 ms | Perte de commande dans les cas de panne | Échantillons 50, 250 et 750 µs plus tard |
| 87, 89 et 91 ms | Arrêt du cœur puis AV puis IO | Résidus à 88,9 puis 90,9 et 93,9 ms |

La première rampe commence 6 ms avant la deuxième, puis le cœur est demandé 6 ms plus tard. Ce calendrier remplace pour ces essais les instants 3, 9 et 13 ms du banc de plateau. Les charges sont imposées en boucle ouverte, sans horloge, reset physique ni simulation du protocole H113. Les scénarios ouverts poursuivent volontairement les autres commandes sur charges fictives. Ne jamais appliquer cette séquence forcée à un module défaillant.

## Observation et traitement

Les [relevés différentiels](Sequence.csv) et [extrema](Extremes.csv) distinguent les sorties locales, le pont IO et le pont AV mesurés par rapport à la masse ESP. Les trois minima avant charge sont calculés à partir de 5,5, 11,5 et 15,9 ms respectivement. Ils ne donnent pas les instants exacts de franchissement. Les maxima couvrent toute la simulation.

La [relecture C++](observer.cpp) appelle la logique de [H157](../157-camera/rails.hpp) sans la modifier. Chaque point repart d’un état prescrit avec un relevé supposé récent. SYS est fixé à 3,6 V pour isoler les défauts de rails, la tension de chaque pont est doublée puis arrondie au mV. L’incertitude de 5 mV sur les tensions reconstruites est une hypothèse optimiste. L’erreur des résistances et de l’ADC ne sont pas incluses. Le code teste la réaction à un point donné, sans prouver une surveillance continue ni le délai des actionneurs. Les mesures aval sont celles de la simulation. Elles ne sont pas disponibles sur la carte par les deux ADC amont.

Avec 5 mV de garde, la fenêtre amont est de 2,721 à 2,879 V. La source à 2,716 V se situe déjà hors de cette fenêtre avant consommation. Le banc force la suite pour étudier la physique. Une réussite du filtre statique de H159 ou H160 ne garantit donc pas une autorisation réelle de démarrage. Il faut distinguer cible de régulation, tolérance constructeur et fenêtre d’acceptation d’une mesure. Ne pas élargir cette dernière sans justifier la tension au récepteur.

## Résultats à 2,800 V

En [fonctionnement normal](cnormal.txt), les minima pendant les 190 premières microsecondes de la mise en charge sont de 2,78725 V sur IO, 2,78277 V sur AV et 1,47848 V au cœur. Le maximum du cœur est de 1,51299 V. Les résidus mesurés après les trois commandes d’arrêt valent en valeur absolue 0,12 mV au cœur à 88,9 ms, 4,83 mV sur AV à 90,9 ms puis 0,034 mV sur IO à 93,9 ms. Ils sont sous 95 mV aux instants observés. Les valeurs négatives proches de zéro dépendent de la référence de masse.

À 8,9 ms, l’ADC IO indique 1,399724 V en fonctionnement normal et 1,399933 V avec [U151 ouvert](couvert.txt). La différence n’est que de 0,21 mV. Pendant ce temps, IO vaut respectivement 2,79895 V et −0,000087 V. L’état de la sortie ne peut pas être déterminé de manière fiable à partir de cette différence.

| Défaut injecté en charge à 85,2 ms | Rail 50 µs avant | 50 µs après | 250 µs après | Contrôle amont seul à 250 µs |
|---|---:|---:|---:|---|
| [Perte de commande IO](cperteio.txt) | 2,787 V | 1,867 V | 0,365 V | accepte |
| [Perte de commande AV](cperteav.txt) | 2,783 V | 1,792 V | 0,301 V | accepte |
| [Perte de commande cœur](cpertecore.txt) | 1,486 V | 0,106 V | ≈ 0 V | accepte |
| [Perte de commande IO sans décharge active](csansqod.txt) | 2,787 V | 2,206 V | 0,844 V | accepte |

La dernière ligne inclut la consommation des charges fictives. Elle ne prédit pas la décharge en veille. Les [résultats C++](Relecture.csv) montrent le défaut de délai pour la sortie IO absente à 8,9 ms et le défaut de sortie sur les quatre pertes dès l’échantillon à 50 µs. Les codes 0, 3, 4 et 6 désignent respectivement absence de faute, source, sortie et délai. Dans chaque cas de faute testé, les trois demandes de coupure sont émises et une nouvelle commande à 100 µs dans la même instance ne relance rien. Cette preuve ne couvre ni reset du microcontrôleur ni persistance en mémoire non volatile.

**Conséquence.** Un intervalle maximal logiciel de 250 µs ne garantit pas la protection pendant une chute de tension. Même une détection à 50 µs peut intervenir après la sortie de plage. Ne pas déduire une durée sûre pour les broches du capteur de ces seuls résultats. Pour arbitrer entre surveillance et inhibition, vérifier sur charge instrumentée le délai entre premier franchissement et isolement effectif des commandes, de XCLK et des traducteurs, puis mesurer les courants de retour sur les trois rails. Ne pas considérer les points de test accessibles comme des entrées ESP câblées. Le changement d’architecture reste soumis à décision du propriétaire.

## Reproduction et contrôle CPU

Sous jetable.py à priorité basse, exécuter `bash campagne.sh` dans ce dossier. Le [lanceur](essais_complets.py) vérifie la signature de chaque circuit et du modèle TI. Il réutilise les calculs achevés, puis [extrait](lecture.py) 64 mesures par cas et compile le test C++17. Le [journal CPU](ChargeCPU.csv) enregistre les admissions, attentes et suspensions. Au premier lot, LTspice sous Wine a réaffecté ses fils malgré le lancement sur un cœur. Le contrôleur a suspendu le calcul lors des dépassements observés. À partir du cas perteio, un [contrôle supplémentaire](affinite.py) réapplique l’affinité aux fils du seul processus LTspice du répertoire temporaire de la campagne. Les [corrections](Affinite.csv) sont périodiques et ne garantissent pas une limitation instantanée entre contrôles. Aucun autre processus n’est visé.
