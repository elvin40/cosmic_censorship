import re,math,sys
for f in sys.argv[1:]:
    d={}
    for l in open(f):
        m=re.search(r'V (\S+) K (\S+) \| min eig Hess K (\S+) \| minus dKdK (\S+)',l)
        if not m: print(l[:200].strip());continue
        V,K,a,b=map(float,m.groups());d.setdefault(re.split(r' V ',l)[0],[]).append((a,b,K,V,a/math.exp(2*min(K,300))))
    for k,x in d.items(): i=min(x);j=min(x,key=lambda z:z[4]);print(k,'| min eig %.3f (K %.3g)'%(i[0],i[2]),'| minus dKdK %.3f'%min(z[1] for z in x),'| min eig/e^{2K} %.3f (K %.3g)'%(j[4],j[2]))
