import json,chain,data as RD,dn;from chain import *
def j2(a):
    k,x,N,c=a;R=RD.grid(k,51)[-1];RD_grid=lambda *z:dn.grid(R,N,c,2e-3,.75);chain.RD.grid=RD_grid;chain.RD.centre=lambda k,x:(c,.374)
    r=job((k,x,N));r['c']=c;return r
if __name__=='__main__':
    B={}
    for l in open('chain.jsonl'):
        r=json.loads(l)
        if 'E' in r:
            for q in ('E','c1','c2','F'):
                if r[q][0]<(1 if q in 'EF' else 0)-1e-6: B.setdefault((r['z'][0],r['z'][1]),r[q][2])
    print(len(B),B);J=[(k,x,N,c) for (k,x),c in B.items() for N in (401,801,1201)]
    with get_context('fork').Pool(4) as p:
        for r in p.imap(j2,J): print(r['z'],'Kmax %.3f'%r['Kmax'],*['%s %.5g (y %.3f v %.3f K %.3g)'%(q,*r[q]) for q in ('E','c1','c2','F')]) if 'E' in r else print(r)
