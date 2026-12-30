#!/bin/bash
set -eu
python3 compact.py
python3 placer.py
cp placement.csv brut.csv
python3 carte.py
python3 optimiser.py
python3 carte.py
python3 controle.py
python3 plan.py
