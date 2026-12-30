exec(open('sources/recherche.py').read().split('with cf.ThreadPoolExecutor')[0])
urls={'jlc28':'https://jlcpcb.com/api/overseas-pcb-order/v1/shoppingCart/smtGood/getComponentList?keyword=TLV75528PDBVR','lc28':'https://www.lcsc.com/search?q=TLV75528PDBVR','parts28':'https://jlcpcb.com/parts/componentSearch?isSearch=true&searchTxt=TLV75528PDBVR','easy28':'https://easyeda.com/api/components?search=TLV75528PDBVR','lcd28':'https://www.lcsc.com/search?q=TLV75528'}
with cf.ThreadPoolExecutor(4) as ex:csv.writer(open('sources/ldo.csv','w')).writerows(ex.map(get,urls))
