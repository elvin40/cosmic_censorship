"""quantities of solutions 1 to 4 from dn.py. writes data/seq.json"""
from cross import *; import json
def get(nm):
    if nm in ('thr_two','second_K64'): K,nt=(16,96) if nm=='thr_two' else (32,192); d=DN(K,nt,ymatch=.25,oC=10,cfl=.8); c,H,_=from_two(d,'sol/%s.npz'%nm)
    elif nm.startswith('P3'): sg,O,H,e=center_tau('sol/%s.npz'%nm); d=DN(32,192,ymatch=.25,oC=10,cfl=.8); c=np.r_[2/512*np.cos(np.outer(d.w,sg))@O,2/512*np.sin(np.outer(d.w,sg))@O]
    else: u=np.load('sol/%s.npz'%nm)['u']; K=(len(u)-1)//2; d=DN(K,192,ymatch=.25,oC=10,cfl=.8); c,H=u[:-1],np.exp(u[-1])
    w1,w2=d.lines(c,H); L=d.march(c[:,None],np.array([H]),[w2],keep=True); q=d.cone(L[-1][1][...,0],H); return d,c,H,L,q
if __name__=='__main__':
    np.set_printoptions(precision=3,suppress=True,linewidth=190); out={}
    for n,nm in ((1,'thr_two'),(2,'second_K64'),(3,'P3a_K56'),(4,'p4_L_24_K20'),(4,'p4_L_38_K20'),(4,'p4_E_125_K20')):
        d,c,H,L,q=get(nm); t=d.tau*H-np.log(q['XC']); a=q['a']; dt=q['dt']; h0=d.Od@c; dphiC=(d.Dd@q['F'])/H/dt; dphi0=(d.Dd@h0)/H; mu=np.array([(1-l[1][4]/l[1][3])[:,0] for l in L]); i,j=np.unravel_index(mu.argmax(),mu.shape); P=2*H; A=q['am']
        cc=np.concatenate; tt=np.linspace(0,1,2001); f=lambda y:np.interp(tt*H+t[0],np.r_[t,t[0]+H],np.r_[y,y[0]]); ap=f(a)
        r=dict(P=P,a=A,e=A/(1-A),P1a=P*(1-A),Pa=P*A,mumax=mu.max(),muC=(a/(1+a)).max(),amin=a.min(),amax=a.max(),swing0=2*abs(h0).max(),swingC=2*abs(q['F']).max(),XCmin=q['XC'].min(),XCmax=q['XC'].max(),time_a_above_09=2*H*(ap>.9).mean(),time_a_above_08=2*H*(ap>.8).mean(),slope0max=abs(dphi0).max(),slopeCmax=abs(dphiC).max(),x_mumax=float(L[i][1][0,j,0]/q['XC'][j])); out[nm]=dict(n=n,**{k:float(v) for k,v in r.items()}); print(n,nm,{k:float('%.7g'%v) for k,v in r.items()}); print('   a(t) at 24 times',ap[np.arange(24)*2000//24],flush=True)
        o=np.argsort((t-t[np.argmin(a)])%H); print('   d phi/dt on C',np.interp(np.arange(24)/24*H,((t-t[np.argmin(a)])%H)[o],abs(dphiC)[o]))
    json.dump(out,open('data/seq.json','w'),indent=1)
