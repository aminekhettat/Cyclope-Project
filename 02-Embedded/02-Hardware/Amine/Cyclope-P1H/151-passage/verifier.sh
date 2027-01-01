set -eu
python3 -B lire.py
python3 -B controle.py >verification.txt
python3 -B dimension.py
python3 -B dovdd.py
python3 -B dovdd.py AL1
python3 -B dovdd.py AL2
python3 -B dovdd.py AVDD
python3 -B dovdd.py DVDD
python3 -B camera.py
python3 -B commandes.py
python3 -B liaison.py
python3 -B trajets.py
python3 -B clr.py
python3 -B arm.py
python3 -B branche.py
python3 -B pwrok.py
python3 -B armn.py
python3 -B voisinage.py
python3 -B couplage.py
python3 -B reset.py
python3 -B pwdn.py
python3 -B sccb.py
python3 -B percages.py
python3 -B bus.py
python3 -B projection.py
python3 -B acces.py
python3 -B plans.py
python3 -B seuil.py
python3 -B retours.py
python3 -B pont.py
python3 -B vue.py
python3 -B plan.py
python3 -B clk2.py
python3 -B distribution.py
python3 -B resistance.py
python3 -B passage.py
python3 -B valider.py
