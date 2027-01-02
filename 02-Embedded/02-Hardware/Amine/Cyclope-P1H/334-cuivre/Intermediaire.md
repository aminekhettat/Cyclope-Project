# Premiers résultats H334 · hypothèse J

Résistances propres du cuivre à 20 °C, en mΩ, calculées sur les mêmes couples de bornes avec le même pas de maillage que H232. La colonne H333 correspond à la carte du commit a9319c7. Les lignes sont des coefficients diagonaux extraits séparément. La tension disponible dépend aussi des termes croisés avec les autres charges et des éléments hors carte.

| Trajet | Bornes | H227 | H333 |
|---|---|---:|---:|
| Batterie | J3.1 → U1.33 | 98,773 | 100,275 |
| Rail système | U1.34 → U3.10 | 57,384 | 56,850 |
| V33 radio | U3.6 → U4.2 | 81,705 | 87,782 |
| Retour radio | U4.1, U4.40 et U4.41 → U3.8 | 14,210 | 14,459 |
| AL1 | U1.18 → U151.1 | 206,143 | 204,826 |
| DOVDD | U151.6 → J2.14 | 76,846 | 75,306 |

L’augmentation de la résistance de distribution vers le WROOM concerne surtout le trajet aller. Le plan In2 porte la majeure partie de la dissipation de cet essai unitaire. Le [détail par couche](J-V33-0.11-Feuilles.csv) situe le maximum élémentaire sur In2 vers (99,73 mm, 73,25 mm). Sa valeur varie avec le maillage. Contrôler la continuité transversale avant de retenir un changement. Les quelques milliohms gagnés sur AL1 et DOVDD ne suffisent pas à démontrer la tension au connecteur caméra.

## Sensibilité au pas du maillage

Les 23 extractions du profil J comprennent six maillages de contrôle. Les résistances propres à 20 °C sont indiquées en mΩ. La stabilité du résultat avec le maillage porte uniquement sur la discrétisation du modèle.

| Coefficient | Maillage de contrôle | Maillage fin |
|---|---:|---:|
| BAT pack | 100,272 | 100,275 |
| VSYS buck | 56,692 | 56,850 |
| V33 radio | 87,419 | 87,782 |
| GND radio | 14,367 | 14,459 |
| AL1 IO | 204,675 | 204,826 |
| DOVDD IO | 75,191 | 75,306 |

L’écart entre les deux maillages de V33 est inférieur à 0,5 % pour le seul trajet radio. Le supplément de résistance entre H227 et H333 dépasse cet écart. Vérifier tous les ports et les termes croisés avant de conclure sur les tensions en service.
