# H80 · Reprise autonome de la charge à 5 V

F1, F2, F7, F9, F18. Étudier une correction de la plage de réarmement du TPS259474L sans retrait des protections, sans micrologiciel et sans action sur B1. Écarter toute solution autorisant un démarrage fonctionnel ou un réessai automatique sur court-circuit verrouillé. Conserver les ponts UV et OV distincts, le sens de blocage inverse et le détecteur indépendant H68.

V1. Vérifier la coupure statique entre 5,25 et 5,50 V puis la levée de la condition OV à 5,00 V, les tensions de broche, la polarisation et les marges après dispersion. Distinguer une source à 5,00 V d’une source à 5,25 V. Vérifier la dynamique au branchement et en marche, les défauts ouvert et court-circuit, la puissance et le retrait. Un modèle de seuil ne qualifie ni l’état interne de U2 ni la tenue de la charge. Exclure toute variante dangereuse du schéma produit.

V1 et V9. Contrôler séparément le chemin en amont de U2. Les sollicitations de 9 et 20 V de H66 sont des scénarios de défaut, jamais des modes USB négociés. Distinguer une source durable du test ESD et d’une impulsion de courant 8/20 µs. Vérifier D5, C36, les ponts et la vitesse de montée admissible avant toute alimentation physique hors plage.

V7 et V18. Distinguer une source qui revient à 5 V sans débranchement, un retrait réel et une protection verrouillée par surintensité. Comparer les réseaux sans référence série sous retour résiduel. Rechercher une descente de EN/UVLO sous 0,45 V de la fiche TI en plus du seuil de présence. Ne pas commander cette entrée par le logiciel pour contourner un défaut.
