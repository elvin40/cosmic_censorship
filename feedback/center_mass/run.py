from cone import *
import json
out=open('run.jsonl','a')
def row(tag,q,inside=None):
    k=slice(0,None)
    d=dict(tag=tag,R=q['R'],mu=q['mu'],S=q['S'],Z=q['Z'],min_th_R=(q['th']*q['R']/2).min(),max_th_R=(q['th']*q['R']/2).max(),max_thb_R=(q['thb']*q['R']/2).max(),mean2s=float((q['w']*q['z2aff']).sum()/4/np.pi),inside=inside)
    print('  %-22s R %.4f mu %8.5f S %9.4f Z %8.5f  thR/2 [%8.3f,%7.3f] max thbR/2 %8.4f  in %s'%(tag,d['R'],d['mu'],d['S'],d['Z'],d['min_th_R'],d['max_th_R'],d['max_thb_R'],inside)); out.write(json.dumps(d|dict(eps=eps,n=n))+'\n'); out.flush(); return d
def gN(c,xN,ZN):
    """crossing parameter of each ray with N"""
    F=CubicSpline(xN[::-1],ZN[::-1]); l=np.empty(c.n); ls=np.linspace(.02,.985,600); Y=np.array([c.sol.sol(u).reshape(7,-1) for u in ls])
    G=np.abs(Y[:,2])/Y[:,0]**4-F(np.clip(np.abs(Y[:,1])/Y[:,0],xN[-1],1)); G=np.where(np.abs(Y[:,1])>Y[:,0],np.abs(Y[:,1])/Y[:,0]-1,G)
    for i in range(c.n):
        j=np.where(G[:,i]>0)[0][0]; f=lambda u:(lambda y:abs(y[2])/y[0]**4-F(np.clip(abs(y[1])/y[0],xN[-1],1)) if abs(y[1])<=y[0] else abs(y[1])/y[0]-1)(c.sol.sol(u).reshape(7,-1)[:,i])
        from scipy.optimize import brentq
        l[i]=brentq(f,ls[j-1],ls[j],xtol=1e-14)
    return l
for eps in [float(x) for x in sys.argv[2:]]:
    n=int(sys.argv[1]); c=Cone(eps,n); c.table(700); im=np.array([c.imax(i) for i in range(n)]); Dm=c.Dt[im,np.arange(n)]
    lm=np.array([c.lg[j]-c.tht[j,i]*(c.lg[j]-c.lg[j-1])/(c.tht[j,i]-c.tht[j-1,i]) if c.tht[j,i]<0 else np.nan for i,j in enumerate(im)])
    print('== eps',eps,'n',n,' eta where theta=0: pole %.4f equator %.4f; (first ray, not the pole: the pole ray has theta=2/s for ever)'%(1-lm[0],1-lm[n//4]))
    xN,ZN=Ncurve(eps); lN=gN(c,xN,ZN); qN=c.sec(lN); print('  eta of C_p cap N: pole %.4f equator %.4f'%(1-lN[0],1-lN[n//4]),' s: %.4f %.4f'%(qN['aff'][0],qN['aff'][n//4]))
    row('C_p cap N',qN)
    print('  theta on C_p cap N:',np.round(qN['th'][:n//4:max(1,n//32)],3))
    print('  D at N / Dmax:',np.round(np.array([qN['D'][i]/Dm[i] for i in range(0,n//4,max(1,n//32))]),3))
    for R in np.array([.2,.5,.8,.9,.97,.99,.997])*Dm.min():
        l=c.SR(R)
        if l is not None: row('D=R',c.sec(l),'%.2f'%np.mean(l<lN))
    for h in(.7,.5,.4,.3,.2,.1,.05): row('eta=%.2f'%h,c.sec(1-h),'%.2f'%np.mean(1-h<lN))
