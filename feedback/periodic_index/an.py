import json,glob
for f in sorted(glob.glob('field_*.json')):
    R=json.load(open(f)); C=R.get('C'); 
    if not C or len(C)<40: continue
    print('=====',f)
    for j,nm in ((1,'label'),(2,'central')):
        c=lambda q,t:(sum(z[0]>t for z in q),sum(z[0]>t and abs(abs(z[1])-1)<1e-6 for z in q),sum(z[0]>t and abs(z[1])<1e-6 for z in q)); p=None; o=[]
        for r in C:
            k=c(r[j],1.002)
            if k!=p: o.append('%.3f:%d(-%d,+%d)'%(r[0],*k)); p=k
        print(nm,'rates>1.002: eps:total(neg,pos)',' '.join(o))
    for r in C:
        if r[0] in (0.,) or r[0]>.84: print('  %.3f L %s | C %s'%(r[0],*[' '.join('%+.4f(%.2f)'%tuple(z) for z in q[:9 if nm else 9] if z[0]>-.3) for q in r[1:]]))
