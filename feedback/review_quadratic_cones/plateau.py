"""Exact plateau (sympy) and the kernel k~ on solution 5: K(x,w)=(B/x^2)(w/x) k~. Also sigma-theta, V_x on the plateau. And size of the amplitude source S against h_x."""
from flow import *; import sympy as sp
x,w,y,s,z=sp.symbols('x w y s z',positive=True); th=1; a=1; B=x; sg=1; c2=(1+a)*(2*sg-3*th+th**3); mh=sp.integrate(2*th*s/s,(s,w,x))/B; k=3*(1+a)*th**2+c2*mh-3*a; h=sp.log(x); hb=sp.integrate(h.subs(x,y),(y,0,x))/x
print('exact plateau: h=log x: theta =',sp.simplify(h-hb),', sigma =',sp.simplify(x*sp.diff(h,x)),', x d_x log(1+a)-(theta^2-a)=0 for a=1; V=(B/x)(sigma+a theta) =',sg+a*th,'(constant); k~ =',k,'; with sigma=0 (wrong): ',sp.simplify(3*(1+a)-3*a+(1+a)*(-3+1)*mh),'| h_t-(B-x)h_x-(aB/x)theta for h=t+log x:',1-0-1)
b=Flow('5',600)
for ta in (.75,1.5,2.5):
    f=b.bg(b.smin+ta/b.H); X=f['x']; K=b.K(f); q=b.C[-1]*f['xs']; pl=np.where((abs(f['th']**2-1)<.02)&(abs(f['a']-1)<.05))[0]; i=pl[-1]; j=pl[(X[pl]<.9*X[i])]; kt=K[i,j]/q[j]*X[i]**3/(f['B'][i]*X[j]); print('solution 5, tau %.2f: plateau x in [%.4f,%.3f] (log-length %.2f), theta %+.3f; sigma/theta in [%.3f,%.3f]; |V_x|x/|V| <= %.3f; k~(x_outer,w), w on the plateau: %.3f to %.3f; 8w/x-5 there: %.3f to %.3f'%(ta,X[pl[0]],X[i],np.log(X[i]/X[pl[0]]),f['th'][i],(f['sgm']/f['th'])[pl].min(),(f['sgm']/f['th'])[pl].max(),abs(X*f['Vx']/f['V'])[pl].max(),kt.min(),kt.max(),(8*X[j]/X[i]-5).min(),(8*X[j]/X[i]-5).max()),flush=True)
for nm,N in (('1',200),('3',300),('5',400)):
    b=Flow(nm,N); R=[]
    for i in range(120):
        f=b.bg(i/120); X=f['x']/f['rc']; w=np.zeros(N); w[1:]=f['x'][1:]**-2*(X[1:]**2/(1+X[1:]**2))**2*(1-f['x'][1:]); r=np.sqrt(np.maximum(b.C[-1]*f['xs']*w,0)); e=r*f['Vx']; e/=np.linalg.norm(e); Z=r*f['hx']; Z-=e*(e@Z); n=np.linalg.norm(Z); u=Z/n; S=r*(b.K(f)@f['hx']-f['W']*f['xi']*f['th']*((1+f['a'])*f['th']**2-3*f['a'])); S-=e*(e@S); R.append(((S@u)/n,np.linalg.norm(S-u*(S@u))/n))
    R=np.array(R); print('solution',nm,'source S of the amplitude equation in units of |h_x|: mean of the part along h_x %.2f (range %.2f to %.2f), part orthogonal to h_x: mean %.2f, max %.2f'%(R[:,0].mean(),R[:,0].min(),R[:,0].max(),R[:,1].mean(),R[:,1].max()),flush=True)
