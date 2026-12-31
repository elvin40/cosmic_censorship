import os,sys; sys.dont_write_bytecode=True; os.environ['REG']='3e-6'; W=os.path.dirname(os.path.abspath(__file__)); os.chdir(W+'/../examples'); sys.path[:0]=[W+'/../examples']
import warnings; warnings.filterwarnings('ignore')
from search import *
for cl in ('alt','per'):
    R=[json.loads(l) for l in open('data/search_%s_reg.jsonl'%cl)]; old={json.loads(l)['seed']:json.loads(l) for l in open('data/uniform_mean_weight/search_%s_reg.jsonl'%cl)}
    alt=cl=='alt'; good=lambda s:s and abs(s['P']-3.44545)<.02; thr=[r for r in R if any(good(s) for s in (r.get('sol') or []))]; oth=[r for r in R if r not in thr]; e=[r for r in oth if 'err' in r]; s1=[r for r in oth if 'r2' not in r and 'err' not in r]; rest=[r for r in oth if 'r2' in r]
    print(cl,'starts',len(R),'thr',len(thr),'P0 %.2f-%.2f'%(min(r['P0'] for r in thr),max(r['P0'] for r in thr)),'no stage 2',len(s1),'err',len(e),set(r['err'] for r in e),'other a<.49',sum(r['a2']<.49 for r in rest),'>=.49',sum(r['a2']>=.49 for r in rest)); lo=[r for r in rest if .0<r['a2']<.49]; b=min(lo,key=lambda r:r['r2']); print('  min residual a<.49: %.1e P %.3f a %.3f'%(b['r2'],b['P2'],b['a2']),' errors with a2:',[(round(r.get('a2',-1),2)) for r in e])
    print('  end points with 6.5<P<9 and a>.6:',[(round(r['P2'],2),round(r['a2'],3),'%.0e'%r['r2']) for r in rest if 6.5<r['P2']<9 and r['a2']>.6],' P2>6:',sum(r['P2']>6 for r in rest),' starts P0>6',sum(r['P0']>6 for r in R),'a2>.6',sum(r['a2']>.6 for r in rest))
    m=0;mo=0;n=0
    for r in [r for r in R if 'r2' in r and r['r2']<1][:40]:
        S2=Shoot(10,160 if r['P1']<7 else 240,alt,L=max(14.,1.3*r['P1'])); z=S2.res(np.array(r['y']),True,int(S2.L*S2.n/r['P1'])); n+=1; y=np.array(r['y']); f=np.linalg.norm(z[0][:len(z[0])//2 if alt else None])/np.sqrt(len(z[0])/(2 if alt else 1)) if z else np.nan; q=np.linalg.norm(REG*np.repeat(S2.k,2)**2.*y[:S2.nc]/np.linalg.norm(y[:S2.nc])); m+=abs(np.hypot(f,q)/r['r2']-1)<.05; o=old.get(r['seed']); mo+=bool(o and 'r2' in o and abs(o['r2']-r['r2'])<1e-9)
    print('  stored residual reproduced by the corrected code (5%%): %d of %d; identical to the old file: %d'%(m,n,mo))
# the reported state in the reduced solver: is its residual meaningful at a=.66 (e=1.94)?
from numpy.polynomial import chebyshev as C
z=np.load(W+'/field_3000.npz'); from scipy.interpolate import CubicSpline
T=z['T3'];t=z['t3'];S=CubicSpline(T,z['Y3'][:,0]); s=10.5+np.arange(256)/256*3.838; h=S(s)-(S(10.5)+S(14.338))/2; f=np.r_[h,-h]; c=np.fft.fft(f)/512; amp=2*abs(c[1:60:2]); print('harmonics 1,3,5..: relative size',['%d:%.0e'%(2*i+1,a/amp[0]) for i,a in enumerate(amp[:24])])
