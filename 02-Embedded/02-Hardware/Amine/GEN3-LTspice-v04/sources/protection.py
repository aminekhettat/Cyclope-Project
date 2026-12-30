exec(open('sources/recherche.py').read().split('with cf.ThreadPoolExecutor')[0])
urls={i:catalog[i]['partdetail_url'] if i in catalog else 'https://jlcpcb.com/partdetail/'+i for i in 'C55266 C25819 C4216'.split()}
urls.update(tps2553="https://www.ti.com/lit/ds/symlink/tps2553.pdf",sw="https://www.ti.com/lit/zip/slvm425b")
with cf.ThreadPoolExecutor(4) as ex:csv.writer(open('sources/protection.csv','w')).writerows(ex.map(get,urls))
