"""Obstruction: K(y,v) for small y is NOT convex in h0 if one only asks for a regular solution up to (y,v). Two smooth pulses, inner at c1 with L0=x^2 l > 1/2, outer weak one at c2.
Second derivative form of K_y(0,V) and of K(y,V) at finite y along the direction (dx,dy) with smallest eigenvalue; central differences; three grids."""
from beyond import *
def grid(q,c1,w1,c2,w2): 
    f=lambda c,w:c+w*np.linspace(-5,5,q);x=np.r_[np.linspace(0,c1-5*w1,q)[:-1],f(c1,w1),np.geomspace(c1+5*w1,c2-5*w2,q)[1:-1],f(c2,w2),np.linspace(c2+5*w2,1.2*c2,q//4)[1:]];return x
c1,w1,c2,w2=.002,.0002,1.,.03
for q in (100,200):
    v=grid(q,c1,w1,c2,w2);p1,p2=G(v,c1,w1),G(v,c2,w2)
    A=quants(v,p1);l=A['L'][0,-1]
    for x2 in (.4,1.,1.6):
        X=np.array([np.sqrt(x2/l),0.]);B=quants(v,.1*p2);X[1]=np.sqrt(.05/(B['L'][0,-1]*100))  # outer y^2=.05
        e=np.array([.02*X[0],.02*X[1]]);
        def F(a,b): Q=quants(v,(X[0]+a*e[0])*p1+(X[1]+b*e[1])*p2);I=[0]+[int(np.searchsorted(v,z)) for z in (.0001,.0002,.0004)];return np.array([Q['K_y'][0,-1]]+[Q['K'][i,-1] for i in I[1:]]),1-np.exp(-np.nanmax(Q['-log om'][0])),np.nanmax(1-np.exp(-Q['-log om'][:I[-1]+1]))
        O=[[F(a,b)[0] for b in (-1,0,1)] for a in (-1,0,1)];O=np.array(O);H=np.array([[O[2,1]-2*O[1,1]+O[0,1],(O[2,2]-O[2,0]-O[0,2]+O[0,0])/4],[0*O[0,0],O[1,2]-2*O[1,1]+O[1,0]]]);
        o=[]
        for k in range(4): h=H[:,:,k];h=h+np.triu(h,1).T;w,U=np.linalg.eigh(h);u=U[:,0];o.append('eig/max %.4f (direct midpoint 2nd diff/K %.2e)'%(w[0]/w[1],((lambda P,M,Z:(P+M-2*Z)/Z)(F(*u)[0],F(*-u)[0],O[1,1]))[k]))
        print('N',len(v),'L0 inner',x2,'mu first cone %.3f, max mu to y=.0004 %.3f'%F(0,0)[1:],'| K_y(0):',o[0],'| K(y,V), y=.0001,.0002,.0004:',*o[1:],flush=True)
