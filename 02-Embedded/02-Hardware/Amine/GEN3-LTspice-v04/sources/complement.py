exec(open('sources/recherche.py').read().split('with cf.ThreadPoolExecutor')[0])
urls={i:catalog[i]['partdetail_url'] if i in catalog else 'https://jlcpcb.com/partdetail/'+i for i in 'C221681 C4190 C25804 C23162 C22940 C31850'.split()}
urls.update(pesd2=catalog['C85402']['datasheet_url'],spice='https://assets.nexperia.com/documents/spice-model/PESD5V0S1UL.prm',sim='https://ds.murata.co.jp/simsurfing/index.html?lcid=en-us',sem='https://weblib.samsungsem.com/mlcc/mlcc-ec-data.do?partNumber=CL21A226MAQNNNE',ov='https://www.ovt.com/products/ov3660/')
with cf.ThreadPoolExecutor(4) as ex:csv.writer(open('sources/complement.csv','w')).writerows(ex.map(get,urls))
