set -eu
python3 -B synthese.py
python3 -B projection.py
python3 -B vue.py
python3 -B controle.py >verification.txt
python3 -B plans.py
python3 -B controle_s.py
