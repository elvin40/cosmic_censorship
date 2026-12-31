"""RefAplusB.dat of arXiv:1203.3766 -> refAB.pkl: coefficients rounded to 2^-150 on 100x200, plus the exact sum of weighted moduli of everything dropped. usage: pack.py RefAplusB.dat"""
import sys,re,pickle,os
from fractions import Fraction as Fr
sys.set_int_max_str_digits(10000)
t=open(sys.argv[1]).read(); parts=t.split('\nField\n'); mi=int(re.search(r'coeff (-?\d+)',parts[0]).group(1)); mu=round(Fr(mi,2**(650-150)))
out=[]
for p in parts[1:]:
    g=lambda k:int(re.search(k+r' (-?\d+)',p).group(1)); M,N=g('num_m'),g('num_n'); assert g('TwoExp')==-650
    z=re.findall(r'\((-?\d+),(-?\d+)\)',p); assert len(z)==M*N,(len(z),M,N); keep={}; drop=0.; 
    for i,(a,b) in enumerate(z):
        m,n=divmod(i,N); a,b=int(a),int(b)
        if m<100 and n<200: ra,rb=round(Fr(a,2**500)),round(Fr(b,2**500)); keep[m,n]=(ra,rb); a-=ra<<500; b-=rb<<500
        if a or b: drop+=float(Fr(abs(a)+abs(b),2**650))*(65/64)**m*1.25**n
    out.append((keep,drop)); print(M,N,'weighted dropped',drop)
pickle.dump((mu,out),open(os.path.dirname(os.path.abspath(__file__))+'/refAB.pkl','wb'))
