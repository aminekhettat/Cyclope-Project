# Cyclope GEN3 – Dossier de décision P1F

Révision documentaire du 30 décembre 2026. La référence matérielle reste P1E. La mise en production et les essais portés restent bloqués.

## Trois décisions avant le prochain schéma

- Séparer la recharge et l’autorisation d’allumage. Même si la puce d’alimentation se réveille, aucun démarrage de l’ESP32 ou de la caméra ne doit être possible sans geste volontaire.
- Séparer le cœur caméra de la sortie ALDO3. Retenir pour étude un régulateur fixe de 1,5 V et isoler les interfaces lorsque le capteur est hors tension.
- Conditionner le démarrage à une alimentation valide. Le profil de démarrage de l’AXP2101, la tension du module caméra et les limites du pack restent à confirmer.

## Lecture

Le document HTML rassemble le dossier par chapitres. Les tableaux CSV détaillent les calculs de l’AMDEC, le lien entre repères et blocs et le plan de vérification. F signifie fonction, B bloc matériel et V vérification. Les risques M et T proviennent de P1, les risques N complètent cette analyse. Les repères U, J, R, C et TP suivent la carte P1E. Les preuves et leurs limites figurent en fin de dossier.

## Complément R2 du 30 décembre 2026

Commencer par le chapitre 08. Les ajouts R2 précisent les critères de décision pour la prochaine carte. Toute évolution fonctionnelle doit conserver le même lien entre service, bloc, risque, essai et preuve. La carte P1E est inchangée. Aucun risque clos.

## Révision R3

Consulter le chapitre 09 pour les responsabilités et le chapitre 07 pour la limite du verrou découverte après R2. Le chapitre 08 conserve les résultats historiques. Aucun changement de carte.
