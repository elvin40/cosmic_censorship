from kern import *
tf=dict(s2B=3.3323,s3B=5.1803,s4B=7.0329,s5B=8.8658)
g=float(sys.argv[1])
for a in sys.argv[2:]:
    o=G(a,g,1,1,gam=GAM); q=KR(o); n=o.n; t=o.t-tf[a]; r=widths(o,q,1e-5,beta=1.); print(a,'g',g,'LAB',LAB); T=[-3,-2,-1.5,-1,-.75,-.5,-.25,0,.25,.5,.75,1,-t[0]-9]; T=T[:-1]; J=[int(np.argmin(abs(t-v))) if v<=t[-1] else int(np.argmin(abs(t+0-(v-o.H)))) for v in T]
    I=o.I; f=lambda A:' '.join('%7.3g'%A[j] for j in J); print('  t-t_f     ',' '.join('%7.2f'%v for v in T)); row=np.arange(n+1)
    for nm,A in (('|K_rho|',abs(q.Kc[:,q.N0:q.N0+n+1]).sum(1)),('|K_eta|',abs(q.Kc[:,q.N0+n+1:]).sum(1)),('|Ke_rho|',abs(q.Ke[:,q.N0:q.N0+n+1]).sum(1)),('w_rho(xi)',r['wr']),('w_chi(xi)',r['wi']),('w_eta(xi)',r['we']),('max w_rho',r['mx'][:,0]),('max w_chi',r['mx'][:,1]),('rho*(xi)',o.rho[row,I]),('chi*(xi)',o.chi[row,I]),('eta*(xi)',o.eta[row,I]),('theta(xi)',o.F['th'][row,I]),('kap(xi)',o.F['ka'][row,I]),('x_i/rc',o.xi/o.rc),('m*_i/m*_C',o.F['m'][row,I]/o.F['m'][:,-1])): print('  %-10s'%nm,f(A))
