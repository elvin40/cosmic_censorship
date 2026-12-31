"""(1) compare with published kappa and D; (2) minimum of the ratios; (3) continuation through t = 0 to the future light cone (N = -1)."""
import warnings; warnings.filterwarnings('ignore')
from sweep import *
from scipy.optimize import minimize_scalar
R={round(r['w'],6):r for r in json.load(open('sweep_64.json'))}; R2={round(r['w'],6):r for r in json.load(open('sweep_80.json'))}
KHA={1e-5:9.4629170,1e-4:9.45592488,1e-3:9.38660322,.01:8.74868715,.03:7.61774326,.05:6.76491004,.1:5.33435815,.15:4.44235059,.2:3.82545008,.25:3.36750228,.3:3.00990875,1/3:2.81055255,.36:2.66838221,.4:2.47850858,.5:2.09467339,.55:1.93841621,.6:1.79989076,.7:1.56444628,.8:1.37097467,.888:1.2259859}
print('max |lam - KHA| =',max(abs(R[round(w,6)]['lam']-k) for w,k in KHA.items()),'over',len(KHA))
print('gauge mode error',max(min(abs(complex(*c)-1) for c in r['modes']) for r in R.values()),' modes with Re>.5:',{len(r['modes']) for r in R.values()})
q=['lam','cone','sup_in_cone','sonic','Ainf']; print('max diff M=64 vs 80:',{k:max(abs(R[w][k]-R2[w][k]) for w in R if w not in(1.,.995)) for k in q})
print('gauge rate in sonic gauge at 1/3 (published 0.35699):',R[round(1/3,6)]['gauge_sonic'],' m/r at infinity (EC 0.0596):',.5*(1-1/(1+R[round(1/3,6)]['Ainf'])))
print('D:',{w:R[w]['D'] for w in(.001,.01,.03)},'published 1675 1265 720.4')
print('\n   w      lam     mu/(1-mu): sonic  in-sonic  cone  in-cone |ratios sonic cone in-cone | lam*w/in-cone | mu in-cone, mu cone, mu sonic')
for w,r in sorted(R.items()):
    s,c,i=r['sonic'],r['cone'],r['sup_in_cone']; mu=lambda a:a/(1+a)
    print(f"{w:8.5f} {r['lam']:9.6f} {s:.6f} {r['sup_in_sonic']:.6f} {c:.6f} {i:.6f} | {r['lam']/s:.4g} {r['lam']/c:.4g} {r['lam']/i:.4g} | {r['lam']*w/i:.4f} | {mu(i):.5f} {mu(c):.5f} {mu(s):.5f}")
# fine minimum
M=48; y=start(M); wp=1/3; G=[]
for w in np.r_[np.arange(.34,.80,.02),np.arange(.80,.96,.005)]:
    y,_,_=background(w,M,y)
    if w>=.79: G.append((w,modes2(w,M,y)[0].real,measure(w,M,y)))
for name in('sup_in_cone','cone','sonic'):
    x=np.array([g[0] for g in G]); f=np.array([g[1]/g[2][name] for g in G]); i=f.argmin(); j=np.clip(i,1,len(x)-2); p=np.polyfit(x[j-1:j+2]-x[j],f[j-1:j+2],2); v=x[j]-p[1]/2/p[0]
    print('min of lam /',name,'=',np.polyval(p,v-x[j]),'at w =',v,'(grid min',f[i],x[i],')')
# through t=0
print('\nContinuation to t>0 with N as variable (N=0 is t=0, N=-1 is the future light cone)')
M=64; y=start(M); wp=1/3; seqs=([1/3,.2,.1,.03,.01],[.5,.6,.7,.8,.888])
for seq in seqs:
    yy=y.copy(); wp=1/3
    for w in seq:
        for ww in np.linspace(wp,w,max(1,int(np.ceil(abs(w-wp)/.02)))+1): yy,_,_=background(ww,M,yy)
        wp=w; s=outward(w,M,yy,2e-3); Y=s.sol(s.t_events[0][0]); g=1+w
        def f(N,Q):
            A,o=np.exp(Q[:2]); V=np.tanh(Q[2]); ch2=np.cosh(Q[2])**2; nx=-2+A-(1-w)*o   # N_x/N
            r1=V*(3*(2-g)/2-(2+g)/2*A+(2-g)*o); r2=(2-g)*w*o+(7*g-6)/2+(2-3*g)/2*A
            a,b,c,d=1+N*V,g*(N+V),w*(N+V),g*(1+N*V); det=a*d-b*c
            return [-2*g*V*o*ch2/nx,(d*r1-b*r2)/det/nx,(a*r2-c*r1)/det/nx]
        ev=lambda N,Q: (1+N*np.tanh(Q[2]))**2-w*(N+np.tanh(Q[2]))**2
        ev.terminal=True
        o=solve_ivp(f,[1,-1],[Y[0],Y[2],Y[3]],method='DOP853',rtol=1e-10,atol=1e-12,events=ev,dense_output=True)
        Q0=o.sol(0) if o.t[-1]<0 else [np.nan]*3
        print(f"w={w:.4f} reached N={o.t[-1]:+.4f} A-1 at t=0 {np.expm1(Q0[0]):.5f}, at end {np.expm1(o.y[0,-1]):.5f}, max {np.expm1(o.y[0]).max():.5f}, V end {np.tanh(o.y[2,-1]):.5f}")
