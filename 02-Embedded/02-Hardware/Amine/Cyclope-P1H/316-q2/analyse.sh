set -eu
python3 lecture.py angles python3 coudes.py >AnglesControles.txt
python3 lecture.py traversants python3 traversants.py >Traversants.txt
python3 lecture.py extraction python3 lecture_carte.py
python3 lecture.py voisins python3 blocages.py
python3 lecture.py passages python3 passages.py >Analyse.txt
python3 lecture.py comparaison python3 comparaison.py >Comparaison.txt
python3 lecture.py liaison python3 contacts.py >Recouvrements.txt
