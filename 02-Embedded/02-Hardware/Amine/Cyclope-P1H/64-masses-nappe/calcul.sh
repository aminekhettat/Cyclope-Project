#!/bin/bash
set -eu
export OPENBLAS_NUM_THREADS=1
python3 -B cuivre.py
python3 -B pistes.py
python3 -B essais.py
python3 -B modele.py
python3 -B selection.py
python3 -B controle.py
