from twosided import *
for tag in TAGS[:1]:
    B,S=bgrun(tag,128,Tend=7.5)
    for T in (4.0,4.3,4.6,4.9,5.2,5.6):
        K=kit(B,S,T,64); o=K['o']; Q,P=quot(K); x=o.x
        wl,L=lead(K['P'].T); e=L[:,0].real; w,X=lead(P); r=X[:,0].real; r/=abs(r).max(); e/=e@r
        GV=(o.J@np.diag(x**2)@K['W'])                       # g V / r_c^2
        gv=GV[1:]/x[1:,None]**3
        one=np.ones(o.N); dn=(abs(e)).sum()
        print('T %.2f'%K['T'],'|e*|_1 |r|_inf = %.2f'%dn,'||P-lam r e|| %.2f'%abs(P-w[0].real*np.outer(r,e)).sum(1).max(),'exact l,x0 best margin,d',np.round(best(P,e@Q,r,one),3))
        h=K['h']; c={'amplitude h':h,'h-h(0)':h-h[0],'x':x,'x^2':x**2,'mode':r}; 
        for i in (8,16,24,32,40,48,63):
            l=GV[i]; l=l/(l@r); al=(l@l and (minl1(e[None]@Q,l,one)[0])); print('   l=V(%.2f): dual distance to e* %.3f'%(x[i],al),end='')
            print(' margins:',{k:tuple(np.round(best(P,l*np.sign(l@v),Q@v,one),2)) for k,v in c.items()})
        print('   excitation e*(x0)/|x0|:',{k:round(float(e@Q@v/abs(Q@v).max()),3) for k,v in c.items()},flush=True)
