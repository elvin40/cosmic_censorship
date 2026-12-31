"""How much larger the inputs of Lemma 1 may be near s=1 (sub-interval [0.9921875,1]) before the certificate fails (author's float recursion, NH=57)."""
from rigor import *; import errprop
sc,ws=.984375,.015625; r=stageA(sc,ws,8.5,4,lambda *a,**k:None); C,last,info,sig,ds=r; c=C[3]; M0,Dp=supphic(); s=1.; v=lastline(last,sig[3],ds,ws,1500)
def t(nm,c):
    e=errprop.propagate(c,D,Dp*s,1e-20,0.,cap=.1)
    if e is None: return print(nm,'recursion does not close',flush=True)
    T=[w for w in (tail(v,e,s,M0,x) for x in (1.3,1.2,1.12,1.06)) if w['ok']]; print(nm,'logQ %.3e'%e['q'].max(),'tail:',min((w['meana'] for w in T),default='refused'),flush=True)
for f in (1,2,4,6,8,10,12,16): t('residuals x %g'%f,{k:(x*f if k in('eh','eq','eph','eG','eK','jq') else x) for k,x in c.items()})
for u in (1e-10,1e-8,1e-6,1e-5,1e-4,1e-3): errprop.UP=1+u; t('rounding factor per step 1+%g'%u,c)
errprop.UP=1+1e-10; g=c['KL'].copy(); g[:,-1]=np.minimum(g[:,-1],np.minimum(g[:,0],g[:,1])); g[:,-1]*=0; t('no damping in the last cell',{**c,'KL':g}); t('no damping at all',{k:x for k,x in c.items() if k!='KL'})
