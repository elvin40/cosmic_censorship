"""regular static core: metric static, phi=omega*tau. No free parameter up to scale. s=log r, z=r^2 om^2/L^2 (L=lapse): m'=z/2, L'/L=(mu+z)/(2(1-mu))/r"""
from seq import *; from scipy.integrate import solve_ivp
f=lambda s,y:[y[1]-y[0],y[1]*(2-(y[0]+y[1])/(1-y[0]))]
z0=1e-10; S=solve_ivp(f,[0,40],[z0/3,z0],rtol=1e-11,atol=1e-16,dense_output=True,max_step=.05); mu,z=S.y; i=mu.argmax(); print('static core: max mu %.6f, then min %.6f, limit mu %.6f z %.6f (exact 1/2, 1/2)'%(mu[i],mu[i:].min(),mu[-1],z[-1]))
J=np.array([[-1,1],[0,0.]]); mu0=z0=.5; J[1]=[z0*(-(1-mu0+mu0+z0)/(1-mu0)**2),2-(mu0+2*z0)/(1-mu0)]; print('exponents of r at the fixed point',np.linalg.eigvals(J))
G=np.interp
for n,nm in ((2,'second_K64'),(3,'P3a_K56'),(4,'p4_E_125_K20')):
    d,c,H,L,q=get(nm); j=np.argmax(q['a']); m=np.array([(1-l[1][4]/l[1][3])[j,0] for l in L]); x=np.array([l[1][0,j,0]/q['XC'][j] for l in L]); k=m[:max(3,np.argmax(m>.3)+1)]
    # align scale: radius where mu first reaches 0.3
    r3=G(.3,m[:np.argmax(m)],x[:np.argmax(m)]); s3=G(.3,mu[:i],S.t[:i]); g=np.array([.3,.6,1,1.5,2,3,5,8,12,20,40]); g=g[g*r3<1]; print('solution',n,'at the time of largest a: r(mu=.3)/r_C = %.4f'%r3,'\n   r/r(.3)',g,'\n   mu solution',G(g*r3,x,m).round(4),'\n   mu core    ',G(np.log(g)+s3,S.t,mu).round(4),flush=True)
