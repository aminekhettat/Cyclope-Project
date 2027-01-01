# H192 · Une seconde écriture basse après échec

**Proposition de banc sans changement de matériel.** Après l’échec d’une commande de coupure ou de sa confirmation, l’[adaptateur](repli.hpp) répète uniquement la demande basse de la voie concernée. Limite d’une écriture supplémentaire par voie et par arrêt. Le premier défaut reste enregistré dans le résultat H105. Une confirmation tardive du repos ne réarme rien.

## Comparaison

Les [48 scénarios](Repli.csv) comparent la séquence H105 avec les mesures H172 à la même séquence avec repli. Chaque mode balaie les huit masques. Dans ce fichier le bit 0 désigne le cœur, le bit 1 l’analogique et le bit 2 les IO, dans l’ordre des coupures. Les six lignes à masque nul sont des témoins. Les temps sont simulés avec des écritures de 10 µs et une lecture toutes les 200 µs. Les durées de décharge sont celles du modèle simplifié H190. Chaque erreur provoque le refus de confirmer l’arrêt normal.

| Mode | Injection | Résultat dans les sept masques non nuls |
|---|---|---|
| 0 | Première écriture perdue et signalée | La seconde tentative coupe les voies concernées dans les sept cas |
| 1 | Première écriture perdue, logiciel informé à tort du succès | La mesure aval déclenche le repli dans les sept cas |
| 2 | Refus permanent signalé | Les voies visées restent commandées |
| 3 | Refus permanent silencieux | Même résultat malgré l’acquittement logiciel |
| 4 | Ordre appliqué sans acquittement | Nouvelle écriture basse sans redémarrage de la décharge |
| 5 | Pas de mesure pendant l’étape désignée | Le diagnostic final reste impossible si les lectures manquent toujours à l’étape IO |

Sur les 14 scénarios de perte transitoire, les voies encore commandées sont ramenées à zéro. Sur les 14 scénarios de panne permanente, le repli ne suffit jamais. Le maximum observé avec diagnostic est 12,24 ms, hors synchronisation vidéo et communication avec le PMIC. Ce temps ne constitue pas un délai garanti par le capteur.

## Confirmation finale

La première tentative réutilisait la dernière étape de H172. Elle supposait que les deux rails précédents étaient déjà bas. Le test a échoué lorsque plusieurs décharges se chevauchaient après un repli. Le [journal](ChargeCPU.csv) conserve cet échec. La procédure corrigée attend que le maximum des trois mesures reste bas pendant 500 µs, erreur comprise, et rejette une remontée individuelle après descente. La fenêtre de diagnostic est limitée à 4 ms avec les appels du banc. Le délai de réponse du pilote réel doit être borné séparément.

Les [tests](essais.cpp) ajoutent 27 vérifications de remontée, tension négative, mauvaise session, alerte, qualification, incertitude, chronologie et limite à 95 mV avec 5 mV d’erreur. Le contrôle utilise trois mesures aval supposées disponibles. Le diagnostic reste à arbitrer pour la carte. Un retour bas tardif ne prouve ni le respect de l’ordre électrique ni l’absence d’une surtension antérieure. [Limite matérielle H191](../191-secours/README.md) et [AMDEC](AMDEC.csv).

Depuis ce répertoire, sous jetable.py à priorité basse, utiliser `bash suite.sh`. Aucun essai sur matériel réel et aucune écriture de registre.
