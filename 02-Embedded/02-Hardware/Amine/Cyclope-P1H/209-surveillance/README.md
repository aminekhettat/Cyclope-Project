# H209 · Perte des mesures et retour de SYS en vidéo

**Banc hôte uniquement.** Le séquenceur de [H189](../189-dates/dates.hpp) vérifie la date à la réception d’un échantillon. Son interface ne donne pas accès à la surveillance périodique prévue dans [H168](../168-rearmement/rails.hpp) si plus aucun échantillon n’arrive. La [copie H209](veille.hpp) expose ce contrôle par une méthode séparée. Le firmware du WROOM reste inchangé.

## Tests

- **Absence de données.** Après passage en vidéo, appeler la surveillance à 249 ou 250 µs conserve les trois autorisations. À 251, 500 ou 10 000 µs elle provoque trois demandes de coupure et mémorise une erreur de chronologie. H189 sans nouvel appel reste en vidéo dans le témoin. Le délai réel de réaction inclut la période et la latence de la tâche de surveillance.
- **Émission radio.** Les [720 essais](Observations.csv) injectent les plateaux SYS de [H208](../208-rebond/Rearmement.csv) arrondis au millivolt avec une erreur déclarée de 5 mV. Vidéo déjà active, les trois tensions caméra et les ADC sont imposés conformes pour isoler SYS. Les 720 plateaux avant émission sont acceptés. Pendant l’émission, 432 déclenchent une erreur de source et les trois ordres de coupure. Les 288 autres restent en vidéo. Le critère de lecture est de 3 205 mV après arrondi, contre une cible électrique de 3 200 mV.
- **Rebond.** Après chaque défaut, le banc réinjecte vingt mesures à 3,50 V avec demande de départ. Sur 8 640 sollicitations, aucune réactivation dans la même session. Ces demandes sont injectées directement au séquenceur sans passer par le bouton.

Les [tests C++](essais.cpp) compilent avec contrôle des comportements indéfinis et assertions. La [contre-vérification](verifier.py) rapproche chaque ligne des tensions initiales de H208. Exécuter sous jetable.py à priorité basse `bash suite.sh` puis `python3 cpu.py verifier python3 verifier.py`. [Journal CPU](ChargeCPU.csv).

## Limites avant intégration

La surveillance doit être appelée indépendamment de la réception des mesures, avec accès sérialisé à l’état. Le banc ne couvre pas un blocage de la tâche, la durée de l’armement synchrone, la persistance après reset ou un défaut plus court que l’échantillonnage. Le matériel de confirmation aval demeure à définir. Les ordres de coupure simulés n’établissent ni la décharge effective ni l’inhibition de l’émetteur radio. Conserver les risques [AMDEC](AMDEC.csv) ouverts.
