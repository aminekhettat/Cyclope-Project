# H216 · Surveillance caméra et reprise après reset

**Conserver la référence matérielle H164 et les réserves de [H205](../205-decision/README.md) et [H211](../211-bilan/README.md).** Les adaptateurs restent dans les bancs hôtes. Aucun logiciel installé, aucun schéma ni routage de référence modifié.

| Étape | Preuve obtenue | Risque ouvert |
|---|---|---|
| Attentes de démarrage | Sur [4 806 essais H212](../212-continuite/README.md), tous les silences de 1 ms sont détectés avec les contrôles intermédiaires. | Les 20 et 60 µs de silence ne sont pas détectés. Un blocage du logiciel supprime les contrôles. |
| Reset | [H213](../213-session/README.md) teste 179 images de stockage. Enregistrer le début de session avant activation évite de considérer une panne sans écriture finale comme un arrêt normal dans le modèle. | Une coupure accidentelle peut empêcher le départ suivant. Stockage réel et procédure de récupération accessible restent à qualifier. |
| Passage en vidéo | [H214](../214-relais/README.md) corrige 2 000 décisions sur 4 800 en conservant la date de conversion. | Le contrôle dépend de l’horodatage réel de chaque voie et de la disponibilité de la tâche. |
| Trois voies successives | [H215](../215-balayage/README.md) recoupe les 15 séries de phases H169 et étudie 132 cas. | Un balayage de 100 µs par voie dépasse les 250 µs de fraîcheur. Une supervision indépendante reste à arbitrer. |

## Décision pour la suite

L’intervalle de fraîcheur et le temps de détection d’une excursion sont deux critères distincts. Pour les essais, conserver séparément la date de chaque conversion, rejeter une donnée périmée même si une autre vient d’arriver et conserver la première alerte. Ne pas créditer ces contrôles comme limitation de la surtension de U153. Faire confirmer le brochage et les limites tension-durée du module avant toute évolution physique.

Le [registre](Registre.csv) consolide 202 observations historiques ouvertes dont 108 pour F3, avec des recouvrements entre variantes. L’[audit](audit.py) contrôle les données, les liens de H179 à H215 et les témoins initiaux. Sous jetable.py à priorité basse, utiliser `python3 cpu.py audit python3 audit.py` puis `python3 cpu.py registre python3 registre.py`. [Journal CPU](ChargeCPU.csv). Le journal de [H175](../175-nappe/README.md) reste actif malgré la présence des données brutes. Attendre la fin du processus ou une autorisation d’arrêt ciblée.
