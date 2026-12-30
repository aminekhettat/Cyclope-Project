# Cyclope GEN 3 • Alimentation des deux boîtiers • Amine • v05

Étude locale du 30 décembre 2026 dans CYCLOPE_GEN3_HW. La v04 voisine reste intacte. Premier prototype à tester sur alimentation limitée. Le risque principal concerne les pointes longues à batterie basse. Lire en premier [le complément](rapports/Complement.md) puis [le dimensionnement](rapports/Dimensionnement.md), [les hypothèses](rapports/Modeles.md) et [la validation](rapports/Validation.md).

- [BOM préliminaire](rapports/BOM.csv) et [contrôle JLCPCB](rapports/Disponibilite.csv).
- 286 résultats v04 reproduits par extraction des journaux, sans relancer ces calculs. Voir rapports/audit-v04.txt et rapports/relecture.txt.
- 86 cas complémentaires sous LTspice 26.2.1. Veille et Retour comptent chacun 6 cas, Sonde 42, Reserve 16, Garde 12 et Liaison 4. Fichiers CSV homonymes dans rapports, séparateur point-virgule et unités SI. Le cas dégradé cumule plusieurs dispersions.
- Le témoin TI.csv à 3,7 V, 47 µF, résistance de câble 200 mΩ et pont 280/50 kΩ donne 3,241 à 3,373 V en charge. La courbe a été relue. Ce témoin antérieur et le contrôle Decoupage à 3,2 V sont séparés des 372 cas.
- Le calcul Decoupage avec modèle TI s’exécute sous cyclope-v05-ti.service. Le bilan automatique cyclope-v05-bilan.service génère rapports/Decoupage.md après validation du journal et du binaire. En l’absence du rapport, ne pas conclure sur ce calcul. Le chemin du calcul est dans calculs/dossier-ti.txt. Le banc Detail de v04 était incomplet.
- Les archives brutes, PDF et pages fournisseurs sont conservés localement. Les liens et codes HTTP se trouvent dans sources. Vérifier les licences avant diffusion.

## Reproduire sur la tour

Depuis ce dossier, lancer par exemple les commandes suivantes. Le lanceur crée une copie de travail dans un sous-dossier unique de calculs. Il prépare cas.inc pour Matrice. L’extraction remplace le CSV homonyme, conserver une copie pour toute variante.

```bash
bash lancer.sh Liaison Reserve Garde Veille Retour Sonde
python3 verification.py
python3 avancement.py
```

La commande de vérification relit les résultats archivés de la campagne initiale. Pour extraire de nouveaux résultats, passer à python3 extraire.py les chemins des fichiers .log terminés dans le répertoire indiqué par le lanceur. Le contrôle à découpage se relance séparément avec bash decoupage.sh puis python3 controle_ti.py après la fin des unités. Utiliser les fichiers .cir directement dans LTspice pour explorer les réseaux et les .raw pour les courbes.

Pour remplacer les charges synthétiques, préparer quatre colonnes comme dans exemple-synthetique.csv. Courants en ampères de l’ESP, du cœur et de l’analogique avec IO, sur une fenêtre de 0 à 7,4 ms alignée sur le démarrage du banc. Exécuter python3 profils.py fichier.csv puis bash lancer.sh Mesures. Le générateur refuse d’écraser un modèle existant. L’exemple a servi au contrôle de génération, aucune mesure physique n’a été fournie.
