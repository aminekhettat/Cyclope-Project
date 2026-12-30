exec(open('sources/recherche.py').read().split('with cf.ThreadPoolExecutor')[0])
urls={i:catalog[i]['partdetail_url'] if i in catalog else 'https://jlcpcb.com/partdetail/'+i for i in 'C22809 C22806 C22808 C22807 C22810'.split()}
with cf.ThreadPoolExecutor(4) as ex:csv.writer(open('sources/ilim.csv','w')).writerows(ex.map(get,urls))
