"""symbolic u-theta Einstein equation for polar perturbations (run with ../../step4_check/.venv/bin/python). Writes data/uth.txt"""
import sys,os; sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE+'/../../step4_check')
import derive as d; s=d.s
b,v,U,J,p=map(d.F,['b','v','U','J','p']); Y,Yt,G,r,V,L=d.Y,d.Yt,d.G,d.r,d.V,d.L; Att=d.Y2+L*Y/2; h=s.zeros(4)
h[0,0]=-(v/r+2*b*V/r)*G*Y; h[0,1]=h[1,0]=-2*b*G*Y; h[0,2]=h[2,0]=-r**2*U*Yt; h[2,2]=r**2*J*Att; h[3,3]=-r**2*d.S**2*J*Att
e=s.expand(s.simplify(d.dRic(h,p*Y)(0,2)/Yt)); names={}
def key(a):
    if a.is_Derivative: return a.expr.func.__name__+'_'+''.join('u'*c if x==d.u else 'r'*c for x,c in a.variable_count)
    return a.func.__name__
rep=sorted(e.atoms(s.Derivative),key=lambda a:-sum(c for _,c in a.variable_count)); q=e
for a in rep: q=q.subs(a,s.Symbol(key(a)))
for f in q.atoms(s.core.function.AppliedUndef): q=q.subs(f,s.Symbol(key(f)))
open(HERE+'/data/uth.txt','w').write(str(q)); print(q)
