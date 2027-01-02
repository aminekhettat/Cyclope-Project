# H343 · Contrôle de non-régression des preuves de H333

Avant modification de la CI, les deux suites H288 et H300 couvrent les défauts de lecture de rapports et les écarts bloquant une carte historique. La nouvelle propriété à vérifier est que seule une archive intacte de H333 où ERC, DRC projet, DRC JLCPCB, ouvertures et parité sont à zéro passe le jalon géométrique. La situation informative PCBWay reste comptée. Le contrôle intégral historique doit toujours refuser de libérer la carte.

Tester quatre rapports, les feuilles dupliquées et absentes, les sévérités incomplètes, les sources étrangères, la parité, les connexions ouvertes et les violations ajoutées avec une empreinte cohérente. Injecter aussi des erreurs pendant la lecture. Chaque erreur doit être détectée et la lecture suivante doit réussir après rétablissement. Les profils fictifs dans le dossier jetable testent la lecture des fichiers uniquement. Les empreintes des profils réels restent dans le manifeste d’origine. Les tests hors ligne n’utilisent ni TCP ni ressources matérielles. Ils ne relancent pas KiCad.

## Résultat local

Les [37 injections](343-preuves.txt) ont été détectées. Les 37 relectures après restauration ont réussi. L’archive intacte distingue bien le jalon JLCPCB et le refus du contrôle intégral, avec 131 écarts PCBWay conservés. [Mesures CPU](ChargeCPU.csv). Le job localement défini dans [la configuration GitLab](../../../../../.gitlab-ci.yml) appelle ce contrôle après les deux suites historiques. Aucune exécution GitLab ni qualification de runner n’est revendiquée. Le projet reste sans envoi.
