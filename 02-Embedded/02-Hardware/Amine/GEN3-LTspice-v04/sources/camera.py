exec(open('sources/recherche.py').read().split('with cf.ThreadPoolExecutor')[0])
urls={i:catalog[i]['partdetail_url'] if i in catalog else 'https://jlcpcb.com/partdetail/'+i for i in 'C2867152 C2891263 C49166984'.split()}
urls.update(xc="https://www.torexsemi.com/products/voltage_regulators/series/?name=xc6206",xcdata="https://product.torexsemi.com/system/files/series/xc6206.pdf",tlv="https://www.ti.com/lit/zip/sbvm820",tlv28="https://www.ti.com/product/TLV755P")
with cf.ThreadPoolExecutor(4) as ex:csv.writer(open('sources/camera.csv','w')).writerows(ex.map(get,urls))
