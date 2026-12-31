from hsearch import *
R=[r for r in map(json.loads,open('hsearch.jsonl')) if r['t']=='conc' and r['b']=='logc'];r=R[0];c=np.array(r['c']);b=r['b'];x=r['x']
F=lambda v:c@base(b,v)
for N in (320,640,1280):
    v=gr(b,N);h=F(v);h=h*thr(v,h,1e-10)*x;l,e,K,d=small(v,h,32,True);s=d@grad(v,1e-40j*d,0j*v)[1].imag/1e-40
    if N==320: v0,d0=v,d/np.abs(d).max()
    q=np.interp(v,v0,d0);a=q@grad(v,h+1e-40j*q,0j*v)[1].imag/1e-40;w=q@grad(v,1e-40j*q,0j*v)[1].imag/1e-40
    print(N,'n=32 eig',l,'K',K,'d support',v[np.abs(d)>.05*np.abs(d).max()][[0,-1]],'d.H2.d',s,'| fixed direction of N=320: H %.4g H2 %.4g ratio %.4f'%(a,w,a/w),flush=True)
print(np.round(d0[:120:4],3),v0[:120:4])
