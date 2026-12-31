from evolve import *
np.set_printoptions(precision=4,suppress=True)
print('1. later windows, l=2, k2=.3, h=.02'); T,r,_=run(.3,2,.02,24)
for j,d in enumerate('pJ'): print('  data',d,[round(slope(T,r[j][.5]['Phi'],a,a+4),4) for a in (8,12,16,20)])
print('2. data supported only in .05<x/xc<.35, slopes on [12,16] of Phi(.5), Psi0(.5)')
for K in (.05,.1,.2,.3):
    T,r,_=run(K,2,.02,16,c=.2,wd=.15); print(f'  k2={K}',[round(slope(T,r[j][.5][q],12,16),4) for j in (0,1) for q in ('Phi','Psi0')])
print('3. outer end of grid moved (keep = 3, 5, 8), k2=.1, slope [12,16] and Phi(16)')
for kp in (3,5,8): T,r,_=run(.1,2,.02,16,keep=kp); print('  ',kp,round(slope(T,r[1][.5]['Phi'],12,16),8),r[1][.5]['Phi'][-1])
print('4. shape at T=16: p at x/xc=.3,.5,.9 over p(.5); J(.5)/p(.5). step4 locus.log: k2=.1: .643 1 5.287, -.0753; k2=.2: .649 1 5.162, -.1137; k2=.05: .641 1 5.331 -.0514; k2=.3: .658 1 4.969 -.1527')
for K in (.05,.1,.2,.3):
    T,r,_=run(K,2,.02,16); r=r[1]; print('  ',K,[round(r[q]['p'][-1]/r[.5]['p'][-1],3) for q in (.3,.5,.9)],round(r[.5]['J'][-1]/r[.5]['p'][-1],4))
print('5. behavior at the cone at T=4: d ln|F|/d ln(xc-x), F=(rp)_r, at the last nodes; H=(rJ)_r; kappa-1; and sup|p|, p near the cone')
for K in (.05,.1,.2,.3,1/3):
    T,o,P=run(K,2,.02,4,keep=14,prof=True); q=K/(1-K); d=np.log(P['D']); j=[-1,-100,-200]
    sl=lambda F:np.gradient(np.log(abs(F[:,1])),d)[j]
    print(f'   k2={K:.3f} F',sl(P['F']),'H',sl(P['H']),f'kappa-1={q-1:.4f}  D there {P["D"][-1]:.1e}, p(x->xc)/p(.5)={P["p"][-1,1]/np.interp(.5*P["xc"],P["x"],P["p"][:,1]):.3f}')
print('6. generic rough backgrounds above 1/3, l=2, slope of Phi(.5) on [12,16] and 1-k2')
for K in (.4,.45,.5): T,r,_=run(K,2,.02,16); print('  ',K,[round(slope(T,r[j][.5]['Phi'],12,16),4) for j in (0,1)],1-K)
print('7. l=4, 6 slopes [12,16] (step4: l=4 .9536 .9057 .8055 .7015)')
for K in (.05,.1,.2,.3): T,r,_=run(K,4,.02,16); print('  ',K,[round(slope(T,r[j][.5]['Phi'],12,16),4) for j in (0,1)])
print('8. l=2 with the l=3 center closure, k2=.1:',end=' '); T,r,_=run(.1,2,.02,16,core=(6,24,3)); print([round(slope(T,r[j][.5]['Phi'],12,16),4) for j in (0,1)])
