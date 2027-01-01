# H100 · Le pont du TPS63802 peut-il éviter une adaptation vidéo ?

**Décision.** Conserver la cible 3,3 V et les deux composants du pont. Le remplacement de la résistance haute par une 56 kΩ à 0,1 % améliore le budget théorique. Il ne justifie pas de valider la liaison directe. Écarter la baisse à 3,245 V comme solution de série. Ne pas engager le routage.

## Pourquoi reprendre H87

Dans H07 et H94, la source à 3,32 V est toujours testée avec le pont au coin bas, celle à 4,4 V avec le pont au coin haut. Pourtant, la même carte doit supporter les deux conditions de source. H87 estimait une latitude de 11,5 mV à 95 % avec une réserve visée de 50 mV. Ce chiffre ne couvrait pas les coins croisés.

Le [banc LTspice](pontH100.cir) rejoue séparément les minima et maxima par µs de 530 à 760 µs de H07, H97 et H99. On retire la consigne théorique du pont du cas d’origine, puis on ajoute la consigne d’un pont indépendant. Les écarts dynamiques sont ainsi supposés constants. Chaque pont utilise un amplificateur idéal de gain 10⁸ et deux résistances. Le [journal](pontH100.log) comporte 8 consignes et 40 extrema. Les lois des nœuds donnent V = VFB × (1 + R9 / R10) + IFB × R9. Écart de vérification inférieur à 0,33 µV, sans préjuger de la précision physique.

La [fiche TI, tableau des caractéristiques électriques, page 6](https://www.ti.com/lit/ds/symlink/tps63802.pdf) spécifie 500 mV avec ±1 % en PWM et un courant de polarisation de 5 nA typique, 100 nA maximal. Le signe négatif est une sensibilité. La précision PWM ne garantit pas la plage en PFM. Les dérives thermiques et de vieillissement restent à ajouter. Le modèle idéal annule ces dispersions et les tolérances des résistances. H101 contrôle séparément la variation de forme à référence interne inchangée.

## Résultats sur les cinq profils

| R9 au-dessus de R10 de 10 kΩ à 0,1 % | V33 min et max en V | Pire marge haute à 95 % | Réduction minimale de l’excursion pour viser 50 mV |
|---|---:|---:|---:|
|56 kΩ ±1 %|3,004 à 3,550|−87,6 mV|179,8 mV|
|56 kΩ ±0,1 %|3,028 à 3,525|−68,4 mV|129,4 mV|
|54,9 kΩ ±0,1 %|2,974 à 3,469|−26,6 mV|127,9 mV|
|3,3 V idéal, sans dispersion|3,073 à 3,480|−35,2 mV|41,0 mV|

La dernière colonne compare la largeur de l’enveloppe rejouée à la plage de 3 V à 3,366611 V calculée en H99. La marge emploie les 65 variantes de nappe qui respectent les rails parmi les 96 de H65. L’hypothèse VOH = 95 % de DOVDD reste à vérifier sous charge pour les onze lignes. Les chiffres ci-dessus décrivent des sensibilités, sans garantie du capteur ni prédiction des pics réels. La pointe de 858 mA est un stress agrégé. Avec 400 mA seuls et le pont précis, la latitude calculée atteint +42 mV. On ne peut exclure la pointe forte sans caractérisation.

## Choix pour la maquette

Le [relevé JLCPCB](catalogue.csv) indique les quatre références en stock. En 0402, la C852845 à 0,1 % coûte 0,0151 à 0,0249 USD contre 0,0006 à 0,0011 USD pour la C25796 à 1 %. Même encombrement et courant nominal de pont de 50 µA. Aucun gain de masse ni d’autonomie prévu. La C852841 à 54,9 kΩ reste un témoin de calcul. Garder la C190095 en bas. Aucune substitution implantée.

[Rejeu détaillé](rejeu.csv) · [Bilan par courant](bilan.csv) · [AMDEC](AMDEC.csv). Exécuter pont.py, lancer pontH100.cir sous LTspice 26.2.1 puis controle.py. Les entrées proviennent des CSV versionnés.
