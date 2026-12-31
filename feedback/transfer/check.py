"""Checks for TRANSFER_2P1.md. Run: ../.venv/bin/python check.py"""
from math import sqrt, log
def frw_2p1(c, L, s1, n=20000):
    # 2+1 flat scalar universe, Lambda=-L: a_s=sqrt(c-L a^4), s=-eta; past cone R=s; r=a s
    # d_v r = (a - s a_s)/2 (v: eta=(u+v)/2). Integrate q=a-s*a_s directly: q' = -s a_ss = 2 L s a^3
    a=q=0.0; s=0.0; h=s1/n; out={}
    f=lambda s,a:(sqrt(c-L*a**4), 2*L*s*a**3)
    for i in range(n):
        k1=f(s,a); k2=f(s+h/2,a+h/2*k1[0]); k3=f(s+h/2,a+h/2*k2[0]); k4=f(s+h,a+h*k3[0])
        a+=h*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6; q+=h*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6; s+=h
        out[i+1]=(s,a,q)
    return out,n
o,n=frw_2p1(1.,1.,0.4)
for i in (n//8,n//4,n//2):
    s,a,q=o[i]; s2,a2,q2=o[i+n//200]
    rate=log(q2/q)/log((a2*s2)/(a*s))        # -d log d_v r / d(-log r)
    a_s=sqrt(1-a**4)
    ratio=q*(a+s*a_s)/a**2/(a*s)**2          # (1-m+|L|r^2)/(|L|r^2) = (1-(s a_s/a)^2)/(L r^2)
    print(f"r={a*s:.4f} rate={rate:.6f}  2/ratio={2/ratio:.6f}")
assert abs(rate-2.5)<2e-3 and abs(2/ratio-2.5)<2e-3
# growth exponent of an exterior change of order j at C, per unit t=-log r
for name,B,w in (("2+1 floor",2,.5),("2+1 homogeneous",2.5,.5),("2+1 q=4",2.875,.5),("3+1 k^2=1/3",1/3,0),("3+1 echoing 1 (numerical)",.386145,0),("3+1 echoing 2 (numerical)",.661013,0)):
    print(f"{name:28s}",[round(B-w+j*(B-1),3) for j in range(5)])
