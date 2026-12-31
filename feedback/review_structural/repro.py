"""Claims 4,5: map form at two or more resolutions, wide t grid (the author's grid stops at 6000, i.e. rate 2.525)."""
from rs import *
CS=np.arange(.2,.96,.02); TS=np.geomspace(1,20000,160)
for k2 in KS:
    for M,d in ((64,24),(96,40),(128,60)):
        try: o,h,L,r=css(k2,M); print('k2 %.5f M %d deg %d newton %.0e rates'%(k2,M,d,r),np.round(np.sort(np.linalg.eigvals(L).real)[::-1][:4],3),text(cone(*setup(o,sl.expm(L*HE),h,h,d)[:3],CS,TS)),flush=True)
        except Exception as e: print(k2,M,repr(e)[:90])
for tag in TAGS:
    B,S=bgrun(tag,128,Tend=7.8)
    for T in ((4.0,4.3,4.6,4.9,5.05,5.2,5.4,5.6) if tag==TAGS[0] else (4.0,4.7)):
        for M,d in ((64,24),(96,48)):
            K=kit(B,S,T,M); print(tag[4:],'T %.2f M %d deg %d'%(K['T'],M,d),text(cone(*setup(K['o'],K['P'],K['h'],-state(B,S,K['T']+HE,M)[1],d)[:3],CS,TS)),flush=True)
