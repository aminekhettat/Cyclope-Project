# H212 · Surveillance pendant les attentes d’armement

**Une lecture en début et en fin d’attente laisse passer un défaut entièrement situé entre les deux.** Sur le banc, le contrôle intermédiaire détecte les 600 absences de données de 1 ms et les 600 indications invalides de même durée. Il laisse passer des défauts courts.

Le [banc C++](essais.cpp) appelle le départ H113 avec les contrôles de durée H210. Il parcourt six attentes de 2 à 33 ms. L’incident commence 500 à 599 µs après le début de l’étape. Les [4 806 essais](Continuite.csv) comprennent six témoins sans incident. Le témoin H210 lit la validité aux limites des étapes. La [proposition](continuite.hpp) conserve ces vérifications et demande aussi un contrôle toutes les 100 µs dans les attentes. Le premier refus interrompt l’étape et entraîne trois demandes de coupure.

| Incident | 20 µs | 60 µs | 120 µs | 1 ms |
|---|---:|---:|---:|---:|
| Absence de nouvelle conversion, dernière valeur conservée | 0/600 | 0/600 | 120/600 | 600/600 |
| Mesure non conforme pendant le défaut | 120/600 | 360/600 | 600/600 | 600/600 |

Les nombres indiquent les refus de départ H212. H210 seul ne refuse aucun de ces incidents. Le [bilan](Bilan.csv) sépare les deux modes. Une valeur conservée ne rajeunit pas la lecture. Si l’acquisition précédente a plus de 250 µs, une valeur fraîche à la reprise ne peut pas effacer l’interruption. La détection prend jusqu’à 299 µs depuis le début de la perte de données, contre 99 µs pour une mesure non conforme. Le banc vérifie aussi les dates futures, décroissantes, les intervalles 249, 250, 251 et 500 µs et le maintien du premier refus.

L’entrée de conformité est simulée et ne prouve aucune tension. Le rythme de 100 µs est une hypothèse. La routine matérielle doit pouvoir abandonner l’attente sans déformer une impulsion et le maintien doit rester surveillé si le logiciel se bloque. La connexion à la dernière conversion réelle avant armement et la transmission de sa date à la surveillance vidéo restent à vérifier. Voir [H169](../169-armement/README.md) pour les défauts électriques et [H209](../209-surveillance/README.md) pour le suivi hors armement.

Sous jetable.py à priorité basse, utiliser `bash suite.sh`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
