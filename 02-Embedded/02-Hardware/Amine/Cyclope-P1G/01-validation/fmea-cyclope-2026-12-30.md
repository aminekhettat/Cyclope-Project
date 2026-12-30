# AMDEC Cyclope · 30 décembre 2026

**Périmètre de conception** — monobloc P1, carte P1E, scénarios P1F et intégration de l’ESP32. Le porteur, la monture, l’environnement humide, le chargeur et le récepteur font partie des interfaces. Le service distant et les processus de fabrication nécessitent leurs propres analyses.

## Lecture du registre

Le registre d’origine contient 26 risques. Le calcul des 26 NPR actuels et des 26 cibles est cohérent. Les trois analyses complémentaires ajoutent sept scénarios énergie, sept scénarios caméra et huit scénarios mécaniques. Des causes communes sont volontairement détaillées à plusieurs niveaux. Les 48 lignes ne représentent donc pas 48 événements indépendants. Ne pas additionner leurs indices.

Le fichier Mesures/Priorites.csv ordonne les événements par priorité sécurité puis par NPR décroissant. Quatorze lignes ont une gravité de 9 ou 10. Les 34 autres atteignent le seuil d’action de 100. Tout danger grave reste suivi indépendamment du produit des notes. Les pilotes proposés figurent dans les annexes et dans Entrees/03-AMDEC.csv.

|Indice|Points de repère retenus|
|---|---|
|S · gravité|1 négligeable, 2–3 gêne mineure, 4–5 dégradation modérée, 6–7 service fortement réduit, 8 fonction principale perdue, 9 danger avec alerte, 10 danger sans préavis.|
|O · occurrence|1 empêchée par conception, 2–3 rare, 4–6 plausible, 7–8 répétée, 9–10 très fréquente ou systématique dans le scénario.|
|D · non-détection|1 détection quasi certaine avant exposition, 2–3 contrôle robuste, 4–6 contrôle partiel, 7–8 détection faible, 9–10 contrôle quasi absent.|
|Calcul|Criticité = S × O. NPR = S × O × D. Les cibles supposent les actions démontrées et conservent la gravité. Les notes O et D sont des estimations de faible confiance hors cas déterministes.|

## Arbitrages transversaux

- **Chaleur et humidité.** Une prise humide reste alimentée avant le disjoncteur. Une sonde décollée peut rester plausible. L’arrêt du CPU ne supprime pas les pertes de charge. Qualifier les deux sources de chaleur et la protection indépendante dans la coque fermée.
- **Image et assistance.** L’incompatibilité de brochage et la cadence obtiennent chacune 560. Une image périmée sans alerte est prioritaire au titre de sa gravité 10, même avec un NPR de 270.
- **Arrêt et service.** Le redémarrage après défaut bref reste bloquant pour le besoin explicite de l’utilisateur, même si sa gravité nominale est inférieure à celle des brûlures. La non-détection concerne la libération avant usage. Un défaut détecté lors de cette revue doit maintenant faire échouer automatiquement le contrôle de révision.
- **Étanchéité et résistance.** Un joint plus serré peut déformer le couvercle, déplacer l’optique et charger la cellule. Refaire contrôle de visée, essai d’intrusion et thermique après les vibrations et après tout changement de matériau.

Chaque scénario reste ouvert jusqu’à une preuve sur la révision retenue, avec instruments identifiés, conditions, extrêmes et conclusion. Le pilote de fonction réévalue ensuite O et D. Une cible calculée n’est jamais une preuve de réduction.
