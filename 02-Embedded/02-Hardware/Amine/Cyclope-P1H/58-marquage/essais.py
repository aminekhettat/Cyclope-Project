"""Objets KiCad en mémoire uniquement, sans placement produit."""
import csv
from controle import k,check,refs,brand,signals,compare
board=k.BOARD()
def label(name):
    t=k.PCB_TEXT(board)
    t.SetText(name)
    t.SetLayer(k.B_SilkS)
    board.Add(t)
    return t

def add(name):
    fp=k.FOOTPRINT(board)
    fp.SetReference(name)
    t=fp.Reference()
    t.SetVisible(True)
    t.SetLayer(k.B_SilkS if name in signals else k.F_SilkS)
    t.SetTextSize(k.VECTOR2I_MM(1,1))
    t.SetTextThickness(k.FromMM(.15))
    fp.Value().SetVisible(False)
    board.Add(fp)
    return fp

fps={r:add(r) for r in refs}
titles=[label(s) for s in brand]
rows=[]
def test(name,expected):
    result=check(board)
    assert result==sorted(expected),(name,result[:5])
    rows.append([name,' | '.join(result) or 'aucun écart','Conforme au résultat attendu'])
test('Jeu complet',[])
import tempfile
with tempfile.TemporaryDirectory() as folder:
    path=folder+'/controle.kicad_pcb'
    k.SaveBoard(path,board)
    result=check(k.LoadBoard(path))
    assert not result,result[:5]
    rows.append(['Relecture KiCad','aucun écart','Conforme au résultat attendu'])
for ref,fp in fps.items():
    fp.Reference().SetVisible(False)
    test('Masqué '+ref,['repère masqué ou incorrect '+ref])
    fp.Reference().SetVisible(True)
fps['TP30'].SetReference('TP3')
test('Troncature TP30',['absent TP30','doublon ou imprévu TP3'])
fps['TP30'].SetReference('TP30')
fps['RN281'].Reference().SetLayer(k.F_Fab)
test('Couche fabrication',['repère masqué ou incorrect RN281'])
fps['RN281'].Reference().SetLayer(k.F_SilkS)
titles[2].SetText('REV P1G')
test('Révision obsolète',['absent REV P1H','doublon ou imprévu REV P1G'])
titles[2].SetText(brand[2])
label('UART_TX')
test('Signal en clair',['doublon ou imprévu UART_TX'])
with open('essais.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow(['Cas','Diagnostic','Verdict'])
    w.writerows(rows)
print(len(rows),'essais')
with open('marquage.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow(['Texte blanc','Fonction du marquage','Signal pour le dossier uniquement'])
    for name,kind in refs.items():w.writerow([name,kind,signals.get(name,'')])
    for name in brand:w.writerow([name,'Produit',''])
