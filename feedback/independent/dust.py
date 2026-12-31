from socp import *
for N in (41,81):
    v=np.linspace(0,1,N);H=v[None]*1.;H=H*.9*thr(v,H);w,K=weights(v,H,N-1,N-1);KK,L,NU,R=background(v,H)
    D=[sum(.5*w[i,j]/L[i,j]**2 for i in range(c+1) for j in (c,c+1) if j>i)/(v[1]) for c in range(N-1)]
    print(N,'dust response per ray',np.round(D[::max(1,(N-1)//20)],2),'last',np.round(D[-3:],2));print('  w rows near center, last cones',np.round(w[-8:-1,-8:],4)*N if 0 else np.unravel_index(w.argmin(),w.shape),w.min())
