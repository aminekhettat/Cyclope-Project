# 38 · Bus parallèle de l’OV3660

**Carte d’étude, fabrication suspendue.** Les huit bits passent maintenant de J2 à l’ESP32-S3 par U301. La [variante précédente](../37-donnees/README.md) en reliait deux. La synchronisation, les commandes et une partie des protections restent ouvertes. Aucune mise sous tension.

![Routage vu de face et correspondance des pastilles](bus.svg)

## Lire la carte

Ouvrir [Principal](KiCad/Bus/Principal.kicad_pro). Par exemple Y2 part de J2.19, arrive sur U301.20, ressort en D0 sur U301.2 et rejoint GPIO4 sur U4.4. Les deux réseaux ont des tensions différentes. Pour suivre un bit, surligner successivement les deux noms indiqués dans [les interfaces](interfaces.csv). Les numéros du dessin sont ceux des pastilles.

|Vérification|Résultat|Limite|
|---|---|---|
|[ERC](Bus-erc.rpt) et [DRC](Bus-drc.rpt) avec parité|0 violation de schéma, de géométrie ou de parité. 40 connexions ouvertes contre 46|VSYNC, HREF, SIOD, RESET, PWDN, STOP et VBUS notamment|
|[Passages de couche](vias.csv)|248 vias dont 42 dans les pastilles. Marge minimale entre trou et bord de pastille de 0,12 mm|Faire confirmer remplissage et métallisation POFV par JLCPCB avant commande, risque IN8|
|[Chronologie](donnees38.csv)|216 cas LTspice. Intervalles minimaux avant et après le front de capture de 6,583 et 7,147 ns|Comparer ensuite aux exigences du récepteur avec les délais réels de la caméra et du traducteur|
|[Assemblage](Cyclope-Bus.blend)|157 empreintes projetées. Seul U4 rencontre la réserve du pad thermique|Hauteurs estimées. Contrôler fiche, fils, tolérances, étanchéité et maintien|

La colonne de huit vias de sortie à x = 90,90 mm utilise un pas de 0,45 mm et un diamètre de 0,30 mm pour un perçage de 0,15 mm. Les pistes de données font 0,10 mm. CPCLK emprunte In5 près du plan de masse. J3 a été décalé de 0,40 mm vers la gauche. Les [distances de sommets](voisins.csv) donnent 0,8 mm au couvercle pour J3 et 1 mm pour J2. La recherche d’intersections de surfaces ne détecte pas un solide entièrement inclus dans un autre.

## Reproduire sur une copie de travail

1. Lancer `bash rejouer.sh "$(mktemp -d)"` avec KiCad 9, pcbnew et g++ puis comparer routes.txt à [Bus.txt](Bus.txt). Le fichier décrit les ajouts au cuivre de base.
2. Exécuter `python3 controle.py`, `python3 mesurer.py` et `python3 plan.py`. Vérifier les [longueurs](bits.csv), avec 1 mm par via traversé.
3. Exécuter `python3 modele.py` puis simuler [donnees38.cir](donnees38.cir) en mode batch sous LTspice 26.2.1 et lire le journal avec `python3 essais.py`. Chaque bit combine trois fréquences de 10 à 40 MHz, trois décalages et trois charges de 10 à 50 pF. Le délai ajouté de 6 ps/mm est une hypothèse. Ce calcul ne vérifie ni réflexions ni diaphonie.
4. Exécuter `python3 enveloppes.py` puis `blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py`. Inspecter les [contacts](contacts.csv) avant de modifier les coques.
