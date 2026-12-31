"""Exponent check of the error terms, order-n existence theorem (LILIU_HIGHER.md, Sections 4-5).
Every bound is a monomial in C, delta, a=F*A, calE, calW, Om(u'), Om(u0), Om(u), |u|.
An LP maximises log(term/target) over all parameters allowed by the hypotheses, normalised by log C = 1.
Result g means: term <= c * C^g * target.  Need g<0 (absorbed) or g<=0 (borderline, with proved inputs)."""
from fractions import Fraction as F
from scipy.optimize import linprog
import math
q=F(1,4); h=F(1,2)
# name: (n, type, {C,d,a,e,w,o,p0,p}, extra outer |u| power)
def B(n,t,C=0,d=0,a=0,e=0,w=0,o=0,p=0,x=0): return dict(n=F(n),t=t,C=F(C),d=F(d),a=F(a),e=F(e),w=F(w),o=F(o),p=F(p),x=F(x))
b={
'chih':B(1,'i',q,0,1),'chih+':B(1,'v',q,0,1,1),'trchi':B(1,'i',0,0,1),'trchi-':B(2,'i',h,1,2),
'Dtrchi+':B(2,'i',h,1,2,1,h),'trchib':B(1,'i'),'trchib-':B(2,'i',q,1,1),'Dtrchib+':B(2,'i',q,1,1,1,h),
'Dtrchib':B(F(5,2),'i',q,F(3,2),F(3,2),1,h),'chibh':B(2,'i',q,1,1),'chibh+':B(F(3,2),'u',q,1,1,1,h,o=1,p=-1,x=-h),
'omega':B(1,'i',q,0,1,0,h),'eta':B(2,'i',q,1,1,1),'etab':B(2,'i',q,1,1,1,h),'dphi':B(2,'i',q,1,1,1),
'eta+v':B(F(3,2),'v',q,h,1,1,o=-1),'eta+u':B(F(3,2),'u',q,h,1,1,o=-1),'etab+v':B(F(3,2),'v',q,h,1,1,h,o=-1),
'dphi+u':B(F(3,2),'u',q,h,1,1,o=-1),'dphi+v':B(F(3,2),'v',q,h,1,1,o=-1),
'Lphi':B(1,'i',q,0,1),'DLphi+':B(1,'v',q,0,1,1),'Lbphi':B(1,'u',w=h),'DLbphi+':B(2,'u',q,1,1,1,o=1,p=-1),
'Lbphi-':B(F(7,4),'u',q,1,1,x=-q),'beta':B(2,'v',q,0,1,1),
'K-u':B(F(5,2),'u',q,h,1,1,o=-1),'K-v':B(3,'v',F(3,8),1,F(3,2),1,o=-1),'K1':B(2,'i'),'K-low':B(3,'i',q,1,1,1),
'betab':B(F(7,2),'u',F(3,8),F(3,2),F(3,2),1,o=1,p=-1),'mu-low':B(3,'i',h,1,F(3,2),1,o=-1),'mu-a':B(3,'i',0,1,1),'mu-b':B(4,'i',h,2,2,1,h),'psi':B(0,'u',w=h),'phiN':B(0,'i',a=1),'Om2-':B(1,'i',q,1,1,w=h,o=2),
'Dmu':B(F(7,2),'i',h,F(3,2),2,1,h,o=-1),
}
for k_ in ['dphi+u','dphi+v','dphi','DLphi+','Lphi','chih','chih+','eta','etab','eta+u','etab+v','eta+v','beta','betab','K-u','DLbphi+']:
    b[k_+'0']={**b[k_],'C':F(0)}
KEY=['C','d','a','e','w','o','p']
def term(W,om,fac,target,mode,wh='',outer=0,need=0):
    """mode 'st': int dv du |u|^W ; 'u': int du ; 'v': delta * ... at fixed u. om = power of Om(u'), outer = power of Om(u)."""
    s={k:F(0) for k in KEY}; s['o']+=F(om); s['p']+=F(outer); U=F(W); X=F(0); nu=nv=0
    for f in fac:
        y=b[f]
        for k in KEY: s[k]+=y[k]
        U-=y['n']; X+=y['x']; nu+=y['t']=='u'; nv+=y['t']=='v'
    if mode in('st','v'): s['d']+=1
    if mode in('st','u'):
        U+=1; assert nu<=2; assert (U<=0 if nu==2 else U<0),('not integrable in u',fac,U)
    if mode=='v': assert nu==0
    if mode=='a': assert nu+nv<=1
    assert nv<=2
    U+=X
    for k in KEY: s[k]-=F(target.get(k,0))
    U-=F(target.get('U',0))
    assert s['d']==-U,('scaling mismatch',wh,fac,s['d'],U)
    # variables: x=log(d/|u|) , a,e,w>=0, o,p0,p ; logC = 1 ; p<=o<=p0<=0
    c=[-float(s['d']),-float(s['a']),-float(s['e']),-float(s['w']),-float(s['o']),0,-float(s['p'])]
    A=[[1,0,2,1,0,2,0],[1,1,0,1,0,0,0],[1,1,0,0,0,2,-2],[0,0,0,0,-1,0,1],[0,0,0,0,1,-1,0]]
    r=linprog(c,A_ub=A,b_ub=[0,-2,0,0,0],bounds=[(None,None),(0,None),(0,None),(0,None),(None,None),(None,0),(None,None)])
    g=math.inf if r.status==3 else -r.fun+float(s['C'])
    return g,float(s['d'])
E1=dict(d=1,a=2,e=2); E2=dict(d=2,a=2,e=2); E4=dict(d=3,a=3,e=2)
T=[]
def add(name,*a,**k): T.append((name,)+term(*a,wh=name,**k))
# tau_1 : energy of (|u|D)^i Lphi, i<=n+1 ; weight |u|^2, volume |u|^2 normalised
for nm,W,om,f in [
 ('trchib- top*Lphi',2,0,['DLphi+','Dtrchib+','Lphi']),('trchib-*DLphi',2,0,['DLphi+','trchib-','DLphi+']),
 ('chibh*DLphi',2,0,['DLphi+','chibh','DLphi+']),
 ('DOm2 Lapl phi',2,2,['etab','dphi+u','DLphi+']),
 ('eta dphi (n+1 on Om)',3,2,['etab','eta','dphi','DLphi+']),('eta+ dphi',2,2,['eta+u','dphi','DLphi+']),('eta dphi+',2,2,['eta','dphi+u','DLphi+']),
 ('trchi DLbphi',2,0,['trchi','DLbphi+','DLphi+']),('Dtrchi Lbphi',2,0,['Dtrchi+','Lbphi','DLphi+']),
 ('omega dphi+^2',2,2,['omega','dphi+u','dphi+u']),
 ('comm Dchib Lphi',2,0,['DLphi+','chibh','Lphi']),('comm K1 dphi',3,2,['DLphi+','K1','dphi']),('comm K- dphi',3,2,['DLphi+','K-v','dphi']),
 ('comm Dchih+ dphi',2,2,['dphi+u','chih+','dphi']),('comm Dtrchi+ dphi',2,2,['dphi+u','Dtrchi+','dphi']),
 ('comm trchi dphi+^2',2,2,['dphi+u','trchi','dphi+u']),('comm chih dphi+^2',2,2,['dphi+u','chih','dphi+u']),
 ('comm K1 Lphi',3,2,['dphi+u','K1','Lphi']),('comm K-low Lphi',3,2,['dphi+u','K-low','Lphi'])]:
    add('tau1 '+nm,W,om,f,E1,'st')
# tau_2 : pair dphi, Lbphi ; outer Om(u)^2
for nm,W,om,f in [
 ('trchi DLb^2',3,-2,['trchi','DLbphi+','DLbphi+']),('chih DLb^2',3,-2,['chih','DLbphi+','DLbphi+']),('omega DLb^2',3,-2,['omega','DLbphi+','DLbphi+']),
 ('Dtrchi Lb',3,-2,['Dtrchi+','Lbphi','DLbphi+']),
 ('DOm2',3,0,['etab','dphi+v','DLbphi+']),('Om+ etab dphi',4,0,['etab','etab','dphi','DLbphi+']),('etab+ dphi',3,0,['etab+v','dphi','DLbphi+']),('etab dphi+',3,0,['etab','dphi+v','DLbphi+']),
 ('Dtrchib+ Lphi',3,-2,['Dtrchib+','Lphi','DLbphi+']),('Dtrchib+ dphi',3,0,['Dtrchib+','dphi','dphi+v']),('chibh dphi+^2',3,0,['chibh','dphi+v','dphi+v']),
 ('comm chih Lb',3,-2,['DLbphi+','chih','Lbphi-']),('comm K1 dphi',4,0,['DLbphi+','K1','dphi']),('comm K- dphi',4,0,['DLbphi+','K-v','dphi']),
 ('comm Dchibh+ dphi',3,0,['dphi+v','chibh+','dphi']),('comm K1 Lb-',4,0,['dphi+v','K1','Lbphi-']),('comm K-low Lb-',4,0,['dphi+v','K-low','Lbphi-'])]:
    add('tau2 '+nm,W,om,f,E2,'st',outer=2)
# tau_3 : beta, (K,sigma)
for nm,W,om,f in [
 ('trchib- beta^2',4,0,['beta','trchib-','beta']),('chibh beta^2',4,0,['beta','chibh','beta']),
 ('eta K1 beta',4,2,['beta','etab','K1']),('eta K- beta',4,2,['beta','etab','K-v']),
 ('chih+ chibh',3,0,['beta','chih+','chibh']),('chih chibh+',3,0,['beta','chih','chibh+']),
 ('Dtrchi trchib',3,0,['beta','Dtrchi+','trchib']),('trchi Dtrchib+',3,0,['beta','trchi','Dtrchib+']),
 ('eta chi chib',4,0,['beta','eta','chih','trchib']),('chih betab',4,0,['beta','chih','betab']),
 ('dphi dphi+',3,2,['beta','dphi','dphi+v']),('chih dphi Lb',4,0,['beta','chih','dphi','Lbphi']),('eta dphi^2',4,2,['beta','eta','dphi','dphi']),
 ('K- trchi K1',4,2,['K-v','trchi','K1']),('K- chih K-',4,2,['K-v','chih','K-v']),('K- chih etab+',3,2,['K-v','chih','etab+v']),
 ('K- chih etab^2',4,2,['K-v','chih','etab','etab']),('sig DLphi dphi',3,2,['K-v','DLphi+','dphi']),('omega K-^2',4,2,['omega','K-v','K-v']),
 ('K- etab beta',4,2,['K-v','etab','beta']),
 ('comm K1 K- beta',5,2,['beta','K1','K-v']),('comm K-low K- beta',5,2,['beta','K-low','K-v'])]:
    add('tau3 '+nm,W,om,f,E1,'st')
# tau_4 : (K,sigma), betab ; outer Om(u)^2 ; weights |u|^6
for nm,W,om,f in [
 ('omega betab^2',6,-2,['omega','betab','betab']),('chih betab^2',6,-2,['chih','betab','betab']),
 ('eta K1 betab',6,0,['betab','etab','K1']),('eta K- betab',6,0,['betab','etab','K-v']),
 ('chih+ chibh',5,-2,['betab','chih+','chibh']),('chih chibh+',5,-2,['betab','chih','chibh+']),
 ('Dtrchi trchib',5,-2,['betab','Dtrchi+','trchib']),('trchi Dtrchib+',5,-2,['betab','trchi','Dtrchib+']),
 ('etab chi chib',6,-2,['betab','etab','chih','trchib']),('chibh beta',6,-2,['betab','chibh','beta']),
 ('dphi dphi+',5,0,['betab','dphi','dphi+v']),('trchib dphi Lphi',6,-2,['betab','trchib','dphi','Lphi']),('etab dphi^2',6,0,['betab','etab','dphi','dphi']),
 ('K- trchib- K-',6,0,['K-v','trchib-','K-v']),('K- chibh eta+',5,0,['K-v','chibh','eta+v']),('K- trchib eta^2',6,0,['K-v','trchib','eta','eta']),
 ('sig DLb dphi',5,0,['K-v','DLbphi+','dphi']),('K- Dtrchib',4,0,['K-v','Dtrchib']),('K- mu_a Dtrchib',6,0,['K-v','mu-a','Dtrchib']),('K- mu_b Dtrchib',6,0,['K-v','mu-b','Dtrchib']),('K- trchib Dmu',6,0,['K-v','trchib','Dmu']),
 ('K- eta betab',6,0,['K-v','eta','betab']),
 ('comm K1 K- betab',7,0,['betab','K1','K-v']),('comm K-low K- betab',7,0,['betab','K-low','K-v'])]:
    add('tau4 '+nm,W,om,f,E4,'st',outer=2)
# mu (H^n), D-transport, target Om^-1 delta |u|^-3 a^{3/2} calE
tm=dict(d=1,a=F(3,2),e=1,o=-1,U=-3)
for nm,W,f in [('trchi/u^2',-2,['trchi']),('trchi mu',0,['trchi','mu-low']),('chih+ eta',-1,['chih+','eta']),('chih eta+',-1,['chih','eta+v']),('Dtrchi etab',-1,['Dtrchi+','etab']),('trchi etab+',-1,['trchi','etab+v']),('DLphi dphi',-1,['DLphi+','dphi']),('Lphi dphi+',-1,['Lphi','dphi+v'])]:
    add('mu '+nm,W,0,f,tm,'v')
# grad mu improved
ti=dict(C=h,d=F(3,2),a=2,e=1,w=h,o=-1,U=-F(7,2))
for nm,W,f in [('Dtrchi/u^2',-2,['trchi-']),('trchi- mu',0,['trchi-','mu-low'])]: add('Dmu(relative C^1/2) '+nm,W,0,f,ti,'v')
# mub, Db-transport weight |u|^3, target Om(u)^-1 delta^{1/2} |u|^{-1/2} a E W^{1/2}
tb=dict(d=h,a=1,e=1,w=h,p=-1,U=-h)
for nm,W,f in [('trchib-/u^2',0,['trchib-']),('chibh+ etab',1,['chibh+','etab']),('chibh etab+',1,['chibh','etab+v']),('Dtrchib+ eta',1,['Dtrchib+','eta']),('DLb dphi',1,['DLbphi+','dphi'])]:
    add('mub '+nm,W,0,f,tb,'u')
# grad trchi' , target Om^-2 delta |u|^-2 a^2 E   (after factor |u|)
tc=dict(d=1,a=2,e=1,o=-2,U=-2)
for nm,W,om,f in [('etab chi^2',1,-2,['etab','chih','chih']),('trchi Dtrchi',0,-2,['trchi','Dtrchi+'])]: add("trchi' "+nm,W,om,f,tc,'v')
# omegab-slashed in H^{n-1}, target delta |u|^-4 a E (then multiplied by |u|^2)
to=dict(d=1,a=1,e=1,U=-4)
for nm,W,om,f in [('etab K1',-1,2,['etab','K1']),('etab K-',-1,2,['etab','K-v']),('etab chi chib',-1,0,['etab','chih','trchib']),('eta^3',-1,2,['etab']*3),('eta eta+',-2,2,['etab','etab+v']),('chibh beta',-1,0,['chibh','beta']),('dphi dphi+',-2,2,['dphi','dphi+v']),('etab dphi^2',-1,2,['etab','dphi','dphi']),('trchib Lphi dphi',-1,0,['trchib','Lphi','dphi'])]:
    add('omb '+nm,W,om,f,to,'v')
# grad trchib H^n, weight |u|^4, target Om(u)^-2 delta aEW^1/2 |u|^0 ... (after pulling (|u|D))
add('Dtrchib+ chibh chibh+',2,-2,['chibh','chibh+'],dict(d=1,a=1,e=1,w=h,p=-2,U=0),'u')

# ---- the bound for mu printed by Li-Liu does not suffice in one place; recorded here
PRINTED=term(6,0,['K-v','mu-low','Dtrchib'],E4,'st',outer=2)
# ---- borderline terms: inputs already proved with constants free of C; need exponent <= 0
L=[]
def low(name,*a,**k): L.append((name,)+term(*a,wh=name,**k))
t=dict(a=1)
low('Lphi: Om2 Lapl phi',0,2,['dphi+u0'],t,'u');low('Lphi: eta dphi',1,2,['eta','dphi'],t,'u');low('Lphi: trchib- phiN',0,0,['trchib-','phiN'],t,'u')
low('Lphi: trchi Lb-',1,0,['trchi','Lbphi-'],t,'u');low('Lphi: trchi- psi',0,0,['trchi-','psi'],t,'u');low('Lphi: Om2- psi',-1,0,['Om2-','psi'],t,'u')
low('chih: D eta',0,2,['eta+u0'],t,'u');low('chih: eta eta',1,2,['eta','eta'],t,'u');low('chih: trchi chibh',1,0,['trchi','chibh'],t,'u')
t=dict(d=1,a=1,e=1,U=-2)
low('eta: chi etab',0,0,['chih','etab'],t,'v');low('eta: trchi etab',0,0,['trchi','etab'],t,'v');low('eta: Lphi dphi',0,0,['Lphi','dphi'],t,'v');low('eta: beta',0,0,['beta0'],t,'v')
t=dict(d=1,a=1,e=1,w=h,U=-1)
low('etab: trchib eta',1,0,['trchib','eta0'],t,'u');low('etab: chibh eta',1,0,['chibh','eta'],t,'u');low('etab: Lb dphi',1,0,['Lbphi','dphi0'],t,'u');low('etab: betab',1,0,['betab0'],t,'u')
t=dict(d=1,a=1,U=-2)
low('chibh: D etab',-1,2,['etab+v0'],t,'v');low('chibh: etab^2',0,2,['etab','etab'],t,'v');low('chibh: trchi chibh',0,0,['trchi','chibh'],t,'v');low('chibh: trchib chih',0,0,['trchib','chih0'],t,'v')
low('trchib: K1',0,2,['K1'],t,'v');low('trchib: K-',0,2,['K-v'],t,'v');low('trchib: trchi trchib',0,0,['trchi','trchib'],t,'v')
low('Lb: Lapl phi',-1,2,['dphi+v0'],t,'v');low('Lb: etab dphi',0,2,['etab','dphi'],t,'v');low('Lb: trchib Lphi',0,0,['trchib','Lphi0'],t,'v')
PRINTED2=term(0,0,['trchi-','trchib'],dict(C=q,d=F(3,2),a=1,e=1,w=h,U=-F(5,2)),'v')
t=dict(C=q,d=F(3,2),a=F(3,2),e=1,w=h,U=-F(5,2))
low('Dtrchib: K-',0,2,['K-v'],t,'v');low('Dtrchib: D etab',-1,2,['etab+v'],t,'v');low('Dtrchib: trchi- trchib',0,0,['trchi-','trchib'],t,'v');low('Dtrchib: trchi trchib-',0,0,['trchi','trchib-'],t,'v');low('Dtrchib: etab^2',0,2,['etab','etab'],t,'v')
t=dict(a=1,w=h,U=-1)
low('omega: eta etab',0,2,['eta','etab'],t,'u');low('omega: etab^2',0,2,['etab','etab'],t,'u');low('omega: K1',0,2,['K1'],t,'u');low('omega: K-',0,2,['K-u0'],t,'u');low('omega: trchi trchib',0,0,['trchi','trchib'],t,'u');low('omega: chih chibh',0,0,['chih','chibh'],t,'u');low('omega: Lphi Lb',0,0,['Lphi0','Lbphi'],t,'u')
t=dict(d=h,a=1,e=1,o=-1,U=-F(3,2))
low('eta+: K-',1,0,['K-v'],t,'a');low('eta+: mu',1,0,['mu-low'],t,'a');low('etab+: K-',1,0,['K-v'],{**t,'w':h},'a')
low('eta+: calE eta',0,0,['eta'],{**t,'e':0,'C':q},'a')   # factor calE from K in H^{n-1}; eta proved C-free
t=dict(a=1,e=1,U=-1)
low('chih+: Dtrchi',0,0,['Dtrchi+'],t,'a');low('chih+: chih etab',1,0,['chih','etab'],t,'a');low('chih+: beta',1,0,['beta0'],t,'a')
t=dict(d=1,a=1,e=1,w=h,o=1,p=-1,U=-2)
low('chibh+: Dtrchib',0,0,['Dtrchib+'],{**t,'C':q,'o':0,'p':0},'a');low('chibh+: betab',1,0,['betab'],t,'a')
t=dict(d=1,a=1,e=1,w=h,p=-1,U=0)
low('mub: trchib eta+',1,0,['trchib','eta+u0'],dict(d=h,a=1,e=1,w=h,p=-1,U=-h),'u');low('mub: Lb dphi+',1,0,['Lbphi','dphi+u0'],dict(d=h,a=1,e=1,w=h,p=-1,U=-h),'u')
low('Dtrchib+: Lb DLb',2,-2,['Lbphi','DLbphi+0'],dict(d=1,a=1,e=1,w=h,p=-2,U=0),'u')
low("trchi'+: chih chih+",0,-2,['chih0','chih+0'],tc,'v');low("trchi'+: Lphi DLphi",0,-2,['Lphi0','DLphi+0'],tc,'v')
t=dict(d=F(3,2),a=F(3,2),e=1,o=1,p=-1,U=-F(7,2))
for nm,W,om,f in [('D K-',-1,2,['K-v']),('etab K1',0,2,['etab','K1']),('etab K-',0,2,['etab','K-v']),('chih chibh',-1,0,['chih','chibh']),('Dtrchi trchib',-1,0,['trchi-','trchib']),('trchi Dtrchib',-1,0,['trchi','trchib-']),('trchi trchib etab',0,0,['trchi','trchib','etab']),('chibh beta',0,0,['chibh','beta']),('dphi Lapl phi',-1,2,['dphi','dphi+v']),('trchib Lphi dphi',0,0,['trchib','Lphi','dphi'])]:
    low('betab zeroth order: '+nm,W,om,f,t,'v')
bad=[t for t in T if t[1]>=0 and t[0]!='mu trchi/u^2']; badL=[t for t in L if t[1]>0]
for t in L: print(f'{t[0]:42s} exponent {t[1]:+.3f}  power {t[2]:.3f}')
print('with the printed bound for mu, the term K- mu Dtrchib has exponent',PRINTED[0])
print('with the printed target for grad trchib in H^{n-1}, the term trchi- trchib has exponent',PRINTED2[0])
print(len(L),'lower-order and borderline terms; failing:',badL)
assert not badL
for t in T: print(f'{t[0]:32s} C-exponent {t[1]:+.3f}   power of delta/|u| {t[2]:.3f}')
print(len(T),'terms; worst',max(T,key=lambda t:t[1])); print('not absorbed:',bad)
print('tau1 terms without positive power (needed for the logarithm):',[t for t in T if t[0].startswith('tau1') and t[2]<=0])
assert not bad
