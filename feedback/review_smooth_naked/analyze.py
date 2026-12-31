import numpy as np,sys
L=[l.strip().split(',') for l in open('scan.csv')]; o=np.array([l[14] for l in L]); w=np.array([l[15] for l in L]); D=np.array([[float(x) for x in l[:14]]+[float(l[16])] for l in L])
sd,H,f,fam,ab,m,mz,thmin,thmax,tham,B0min,qmin,amax,HT,mu=D.T; N=o=='naked'; lo=ab<.5
print('sets',len(L),'outcomes',{x:int((o==x).sum()) for x in set(o)},'<a> <1/2:',lo.sum(),' max|zeta|>1:',(mz>1).sum())
print('cross table rays x march',{(a,b):int(((o==a)&(w==b)).sum()) for a in set(o) for b in set(w)})
h=HT==1
print('(H), <a><1/2:',(h&lo).sum(),'naked',(h&lo&N).sum(),{x:int((h&lo&(o==x)).sum()) for x in set(o)},'max|zeta|>1 among them',(h&lo&(mz>1)).sum(),'by H',[(k,int((h&lo&(H==k)).sum())) for k in (2,3,5)])
print('(H), <a>>=1/2:',(h&~lo).sum(),'naked',(h&~lo&N).sum()); g=thmin>=1
print('theta0>=1, B0<0 somewhere, <a><1/2:',(g&lo&~h).sum(),'naked',(g&lo&~h&N).sum(),'| theta0>=1, <a>>=1/2:',(g&~lo).sum(),'naked',(g&~lo&N).sum())
print('q0>=0 everywhere, <a><1/2:',(lo&(qmin>=0)).sum(),'naked',(lo&(qmin>=0)&N).sum(),'; <a>>1/2:',(~lo&(qmin>=0)).sum(),'naked',(~lo&(qmin>=0)&N).sum())
R=m/ab
for nm,s in (('<a><1/2',lo),('<a>>=1/2',~lo)):
    print(nm,'naked',(s&N).sum(),'max ratio %.4f'%R[s&N].max(),'max mean %.4f'%m[s&N].max(),'max max|theta0| %.4f'%thmax[s&N].max(),'max min|..| %.4f'%thmin[s&N].max(),'max <a> %.4f'%ab[s&N].max(),'max|zeta| naked %.3f'%mz[s&N].max())
    for k in (2,3,5): print('   harmonics',k,'n',(s&N&(H==k)).sum(),'max ratio %.4f max mean %.4f max|th0| %.4f'%(R[s&N&(H==k)].max(),m[s&N&(H==k)].max(),thmax[s&N&(H==k)].max()))
    for p in (.25,.5,1,2,4):
        z=s&(f==p); print('   P/P0',p,'naked',(z&N).sum(),'of',z.sum(),'max ratio %.4f max mean %.4f max<a> %.3f max|th0| %.3f; trapped: min ratio %.3f min max|th0| %.3f'%(R[z&N].max(),m[z&N].max(),ab[z&N].max(),thmax[z&N].max(),R[z&~N].min(),thmax[z&~N].min()))
print('boundary: per <a> bin, smallest trapped ratio, largest naked ratio, smallest trapped max|th0|, largest naked max|th0| (P<=P0 | P>P0)')
for a,b in zip(np.arange(0,.95,.05),np.arange(.05,1,.05)):
    s=[];
    for z in (f<=1,f>1):
        t=z&(ab>=a)&(ab<b); q=lambda v,c,g:'%.3f'%g(v[c]) if c.any() else ' -   '; s.append(' '.join((q(R,t&~N,min),q(R,t&N,max),q(thmax,t&~N,min),q(thmax,t&N,max),'(%d/%d)'%((t&N).sum(),t.sum()))))
    print('%.2f-%.2f '%(a,b),' | '.join(s))
print('best single thresholds, <a><.4: misclassified fraction'); s=lo&(ab<.4)
for nm,v in (('ratio',R),('max|th0|',thmax),('min',thmin),('mean|th0|',tham),('<|zeta|>^2..mean',m)):
    for pn,z in (('P<=P0',f<=1),('P>P0',f>1),('all',f>0)):
        t=s&z; c=np.unique(v[t]);c=c[::max(1,len(c)//400)]; e=[((v[t]<x)!=N[t]).mean() for x in c]; print('  ',nm,pn,'cut %.3f error %.4f base %.3f'%(c[int(np.argmin(e))],min(e),min(N[t].mean(),1-N[t].mean())))
i=np.argsort(-R*(N&lo))[:8]; print('largest ratios, naked, <a><1/2: seed H P fam <a> m ratio max th0'); [print('  ',int(sd[j]),int(H[j]),f[j],int(fam[j]),'%.4f %.4f %.4f %.3f'%(ab[j],m[j],R[j],thmax[j]),w[j]) for j in i]
i=np.argsort(-m*N)[:6]; print('largest means'); [print('  ',int(sd[j]),int(H[j]),f[j],'%.4f %.4f'%(ab[j],m[j]),w[j]) for j in i]
