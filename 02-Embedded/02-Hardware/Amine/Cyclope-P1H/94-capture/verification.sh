#!/bin/bash
set -eu
python3 -B controle.py
python3 -B analyse.py
python3 -B pont.py
