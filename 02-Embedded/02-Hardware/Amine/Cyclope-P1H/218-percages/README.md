# H218 · Perçages internes et apport de cuivre sur H164

**La zone la plus serrée concerne neuf trous thermiques du WROOM sur In2.** Le [contrôle](percages.py) relit la carte H164 sur copie temporaire, remplit les zones KiCad et mesure la distance entre le bord des trous et le cuivre des autres réseaux. Les chiffres sont des distances CAO nominales. Les chiffres après la troisième décimale servent à identifier la limite numérique du tracé.

| Objet | Nombre physique | Minimum observé sur les deux couches internes | Cible de contrôle |
|---|---:|---:|---:|
| Via | 318 | 0,250 mm | 0,20 mm |
| Trou métallisé de composant | 16 | 0,300499 mm | 0,30 mm |
| Trou non métallisé | 2 | 0,2505 mm | 0,20 mm |

Les [672 contrôles](Jeux.csv) incluent les quatre trous oblongs de J1. Le [tableau JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) distingue les trous de via des trous métallisés de composant. Pour les deux trous non métallisés, le seuil piste est étendu aux autres cuivres. Les 12 pastilles traversantes U4.41 ont un anneau de 0,15 mm, au minimum publié pour une pastille PTH multicouche 1 oz et en dessous de la recommandation de 0,20 mm. La réserve nominale de 0,5 µm vers V33 est trop petite pour en déduire une garantie de fabrication. Confirmer avec le fabricant la classification des trous thermiques et le diamètre pris en compte, sans retrancher deux fois les tolérances usine.

Le [second contrôle](pate.py) examine les 336 ouvertures sur les deux faces. Il n’observe aucun recouvrement des trous par la pâte dessinée. Le [jeu minimal](Pate.csv) est de 0,10 mm pour U4.41. Les [surfaces nominales](Thermique.csv) donnent 47,93 % de couverture de pâte sous U4 et 63,06 % sous U1. Le jeu minimal des [pastilles CMS proches](Pastilles.csv) de réseaux distincts vaut 0,20 mm. Ces calculs excluent les compensations du pochoir et ne préjugent pas de la remontée de brasure dans les trous. Vérifier la préparation des pastilles avec l’assembleur et le [guide JLCPCB sur le remplissage](https://jlcpcb.com/help/article/via-in-pad-pofv-guide).

## Masse de l’option H217

Les [surfaces internes hors trous](Masse.csv) valent 882,92 et 535,36 mm². Le passage de 18 à 35 µm ajoute environ 0,216 g de cuivre à 8,96 mg/mm³. À matériaux restants inchangés, le cas haut [H164](../164-diodes/Masse.csv) atteindrait 55,777 g. L’éventuelle diminution de diélectrique à épaisseur totale constante n’est pas créditée. La masse de l’empilage réel doit être confirmée.

Reproduction sous jetable.py à priorité basse avec `python3 cpu.py percages python3 percages.py`, puis `python3 cpu.py toutes_ouvertures python3 pate.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
