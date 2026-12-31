import sys; from full import *
np.set_printoptions(precision=2,suppress=True,linewidth=220)
s,h,H=load(sys.argv[1]+'.npz'); q=s.cone(h,H); t=s.t(H); V=np.linalg.inv(np.cos(np.outer(np.arccos(2*s.z-1),np.arange(s.k))))
T=np.array([[abs(h[i,e*(s.k-1):e*(s.k-1)+s.k]@V.T)[-3:].max() for e in range(s.ne)] for i in range(s.nt)]); print('elements at x',s.eps*np.sinh(s.br))
for i in range(0,s.nt,s.nt//24): print('t %.2f a %.3f log10 tail'%(t[i],q['a'][i]),np.log10(T[i]).round(1),'B0 %.3f'%q['B'][i,0],'h0 %.2f'%h[i,0],'th',np.round(s.ev(np.array([.003,.01,.02,.04,.08,.15,.25,.4,.6,.8]))@q['th'][i],2))
