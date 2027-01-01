from net import *
import xml.etree.ElementTree as ET
root=ET.parse('nets.xml')
seen={}
for v in root.findall('.//net'):
 for p in v.findall('node'):
  n=v.get('name')
  seen[p.get('ref'),p.get('pin')]='NC' if n.startswith('unconnected-') else n
assert len(root.findall('.//comp'))==len(parts)
for r in pins:
 for i,(name,ty,n) in pins[r].items():assert seen.get((r,i),'NC')==n,(r,i,n,seen.get((r,i)))
print(len(parts),'empreintes',len(seen),'broches',len(set(seen.values())-{'NC'}),'réseaux')
