from gen import *
def Aex(e,c,k2):  # exact midpoint of A_+ and A_-
    g=k2+4*e*e; b=2*e*c/g; d=2*e*e*c/g; return np.array([[.5+b,d-c],[d-c,.5-b]])
def k2of(e,c): m=(1-4*e*e); return (m+np.sqrt((1+4*e*e)**2-16*c*c*(1+e*e)))/2
def Qell(C):
    a=(C[0,0]+C[1,1])/2; n=(C[1,0]-C[0,1])/2; t=np.arctan2(n,a); R=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]]); return R@C
def Yell(C): q=Qell(C); a,b,d=q[0,0],2*q[0,1],q[1,1]; return np.array([a*a,2*a*b,b*b+2*a*d,2*b*d,d*d])
if __name__=='__main__':
    ph=np.linspace(0,np.pi,181); th=np.linspace(0,np.pi,401)[:,None]
    for e in (0,.2,.4,.5,.7,1,2,5,50):
        o=[]
        for f in (.1,.3,.5,.7,.8,.9,.95,.99):
            c=f*(e if e>=.5 else e*e+.25)/np.sqrt(1+e*e); A=Aex(e,c,k2of(e,c)); C,HD=HDof(e,c,A); Y=Yell(C); sc=1/(.25+e)
            E,Q,De,X=ErQ(e,c,A,np.zeros(3),np.sin(th),[np.cos(th)*v*sc*4 for v in Y],np.pi/2,ph[None]); i=np.unravel_index(Q.argmin(),Q.shape); o.append((f,De.min().round(4),E.min().round(2),Q.min().round(3),'th',round(float(th[i[0],0]),2)))
        print(e,*o,sep='\n  ')
