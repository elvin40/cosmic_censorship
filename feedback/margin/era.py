"""Share of Kasner epochs with u<=phi, u<=10 along random Gauss-map orbits (exact rational start, 40000-digit): illustration only."""
import random
from fractions import Fraction
random.seed(3)
for n in (1000,4000):
    out=[]
    for _ in range(8):
        bits=int(n*3.8)+200; a,b=random.getrandbits(bits)|1,1<<bits   # x=a/b
        tot=lo=ten=lastgood=0
        for _ in range(n):
            q,rm=divmod(b,a); a,b=rm,a    # 1/x = q + rm/a ; era: u=q+x',...,1+x'
            xs=a/b; tot+=q; lo+= 1+xs<=1.6180339887; ten+=min(q,10 if xs==0 else 9 if 1+xs+9>10 else 10)
        out.append((round(lo/tot,4),round(ten/tot,3)))
    print(n,'eras; (share u<=phi, share u<=10):',out)
