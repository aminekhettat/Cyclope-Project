"""Contrôle des repères complets dans KiCad 9. Lancer depuis ce dossier."""
import csv,sys
from collections import Counter
import pcbnew as k

def read(name):
    with open(name) as f:
        return list(csv.DictReader(f,delimiter=';'))

variant='SYS conservé'
items=[r for r in read('../56-double-surveillance/reperes.csv') if r['Variante']==variant]
refs={r['Repère imprimé']:r['Type'] for r in items if r['Type']!='Produit'}
brand=[r['Repère imprimé'] for r in items if r['Type']=='Produit']
assert len(refs)+len(brand)==len(items)
mounted=[r['Repère'] for r in read('../56-double-surveillance/projections.csv') if r['Variante']==variant]
points=read('../53-integration/plan-sondes.csv')
signals={r['Repère schéma et PCB']:r['Signal dans le dossier de test'] for r in points}
assert len(signals)==len(points) and all(signals.values())
assert Counter(mounted+list(signals)+['R33','C57'])==Counter(refs.keys())
assert all(refs[r]=='Test' for r in signals)
silk=(k.F_SilkS,k.B_SilkS)

def compare(actual,expected):
    a,b=Counter(actual),Counter(expected)
    return ['absent '+r for r in (b-a).elements()]+['doublon ou imprévu '+r for r in (a-b).elements()]

def check(board):
    errors=[]
    names=[]
    products=[]
    def extra(t):
        if t.GetLayer() in silk and t.IsVisible() and t.GetText():
            products.append(t.GetText())
    for fp in board.GetFootprints():
        name=fp.GetReference()
        names.append(name)
        t=fp.Reference()
        if t.GetText()!=name or not t.IsVisible() or t.GetLayer() not in silk:
            errors.append('repère masqué ou incorrect '+name)
        if t.GetTextHeight()<k.FromMM(1) or t.GetTextThickness()<k.FromMM(.15):
            errors.append('taille ou trait '+name)
        for field in fp.GetFields():
            if field.GetId()!=t.GetId():
                extra(field)
        for g in fp.GraphicalItems():
            if isinstance(g,k.PCB_TEXT):
                extra(g)
    for g in board.GetDrawings():
        if isinstance(g,k.PCB_TEXT):
            extra(g)
    return sorted(errors+compare(names,refs.keys())+compare(products,brand))

if __name__=='__main__':
    if len(sys.argv)!=2:
        sys.exit('Usage : python3 controle.py carte.kicad_pcb')
    errors=check(k.LoadBoard(sys.argv[1]))
    for e in errors:print(e)
    print(len(errors),'écarts')
    sys.exit(bool(errors))
