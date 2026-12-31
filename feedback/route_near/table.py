"""modes that agree in every setting. args: sol:M:steps,sol:M:steps,... kinds. Settings: each map, norm order k=1,2, truncation m=0.55M and 0.75M.
A mode is accepted if the multiplier z (reference: first map, k=1, m=0.55M) has a partner within |log z - log z'| < TOL in every other setting. The largest spread is printed.
NOT accepted, but listed: the largest rate, over settings, that has no partner = upper level of grid modes (minimum over settings)."""
import os; os.environ['NORM']='.001,.2'
from orth import *
TOL=float(os.environ.get('TOL','.01')); runs=[tuple(map(int,q.split(':'))) for q in sys.argv[1].split(',')]; ops={}
for kd in sys.argv[2].split(','):
    kind,l=kd.split(':'); l=int(l); S=[]
    for n,M,st in runs:
        fn=HERE+'/data/map_%d_%s%d_M%d_s%d.npz'%(n,kind,l,M,st)
        if not os.path.exists(fn) or int(np.load(fn)['i'])<st: continue
        o=ops.setdefault((n,M),Op(n,M)); Y=halfmap(o,kind,l,st,fn); ms=[int(.55*M),int(.75*M)]
        for k in (1,2):
            Cm,b=compress(o,Y,l,k,max(ms))
            for m in ms:
                j=np.concatenate([np.arange(m)+i*max(ms) for i in range(b)]); w=np.linalg.eigvals(Cm[np.ix_(j,j)]); S.append(np.sort_complex(w[(w.imag>-1e-12)&(abs(w)>1e-3)])[::-1])
    if not S: continue
    H=o.H; dist=lambda z,s:np.min(abs(np.log(abs(s)/abs(z))+1j*abs(np.angle(s*np.exp(-1j*np.angle(z)))))); acc=[]
    for z in sorted(S[0],key=lambda z:-abs(z)):
        d=max(dist(z,s) for s in S[1:])
        if d<TOL: acc.append((np.log(abs(z))/H,abs(np.angle(z))/np.pi,d/H))
    za=[np.exp((a+1j*0)*H)*np.exp(1j*np.pi*p) for a,p,_ in acc]; lev=min(max([np.log(abs(z))/H for z in s if not any(dist(z,np.array([q]))<3*TOL for q in za)]) for s in S)
    print('sol',runs[0][0]%100,kind,'l',l,'settings',len(S),'accepted: rate (phase/pi) spread:',' '.join('%+.4f (%.3f) %.0e;'%a for a in acc[:8]),'| grid level %+.2f'%lev,flush=True)
