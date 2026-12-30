from pathlib import Path
import csv,re,html
urls={row[0]:row[1] for p in Path('sources').glob('*.csv') for row in csv.reader(p.open())}
with open('rapports/stock.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['code','mpn','overseasStockCount','canPresaleNumber','description','page'])
 for p in sorted(Path('sources/cache').glob('C*')):
  s=p.read_text().replace(chr(92),'')
  if '<title>null' in s:continue
  def field(rx):return html.unescape(re.search(rx,s)[1])
  w.writerow([p.name,field(r'<title>(.*?) \|'),field('"overseasStockCount":(\\d+)'),field('"canPresaleNumber":(\\d+)'),field('<meta name="description" content="(.*?)"'),urls[p.name]])
