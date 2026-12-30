exec(open('sources/recherche.py').read().split('with cf.ThreadPoolExecutor')[0])
urls={i:catalog[i]['partdetail_url'] if i in catalog else 'https://jlcpcb.com/partdetail/'+i for i in 'C53421 C52895 C82045 C26537'.split()}
urls.update(pca="https://www.ti.com/product/PCA9306",bss="https://www.onsemi.com/download/models/lib/bss138.lib")
with cf.ThreadPoolExecutor(4) as ex:csv.writer(open('sources/bus.csv','w')).writerows(ex.map(get,urls))
