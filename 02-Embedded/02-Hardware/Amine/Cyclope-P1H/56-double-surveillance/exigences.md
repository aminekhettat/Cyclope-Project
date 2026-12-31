# H56 · Essai complémentaire à V2, V7 et V9

Conserver la surveillance de V33 et le signal PG du H55. Détecter aussi la chute de EN quand PG reste haut, sans commande du S3. Un superviseur à drain ouvert sur MR doit pouvoir imposer le reset même avec V33 retenu. Aucun réarmement fonctionnel automatique. Le signal de mise en sécurité de la caméra doit survivre au reset et reste à vérifier indépendamment. Maintenir la protection de SYS jusqu’à preuve de substitution.

Vérifier au minimum les cas EN alimenté à travers 100 Ω ou 100 kΩ depuis 1,8 ou 3,3 V, niveaux faibles, fuites et coupure haute impédance. Comparer les seuils de détection à ceux du convertisseur. Vérifier la libération de MR, la charge de PWROK et la durée du reset. Rejeter toute variante qui peut autoriser le fonctionnement sûr sur la seule foi d’un modèle de PG idéal. Le cas 40 µs est exploratoire. Évaluer aussi 100 µs, 1 et 4 ms. Les limites du profil usine restent à qualifier.
