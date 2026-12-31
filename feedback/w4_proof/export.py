import pickle,json
from sdp1 import name
for src,dst in (('strong1_30.pkl','cert_one_field.json'),('strong2_1_30.pkl','cert_two_fields.json')):
    if '1_30' in src and 'strong2' in src:
        from strong2b import mk;p=mk();k,zz,nm=pickle.load(open(src,'rb'));F={'%d|%s*%s'%q:str(zz[i]) for q,i in nm.items() if len(q)==3 and q[0] in(0,1)};nnl=__import__('strong2b').nn
    else:
        from strong1 import build;p=build();k,zz,_=pickle.load(open(src,'rb'));F={'%d|%s'%(q[0],name(q[1])):str(zz[i]) for q,i in p.names.items() if q[0] in(0,1)};nnl=[('e','P',0),('m','e',0),('m','e',1),('s0','e',0),('s0','e',1),('s1','e',0),('s1','e',1)]
    json.dump({'kappa':str(k),'mu':str(zz[p.names['mu']]),'F':F,'blocks':[[[str(zz[i]) for i in r] for r in B] for B in p.blocks],'nonneg':[[*q,str(zz[i])] for q,i in zip(nnl,p.nn)]},open(dst,'w'),indent=0)
