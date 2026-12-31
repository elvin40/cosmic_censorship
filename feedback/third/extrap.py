"""period of solution 4 at D=4 extrapolated from THEIR rows (hp/data/solutions_all_D.csv, commit 042699e). Calibration: the same procedure on solution 3, where D=4 is known"""
import numpy as np
S1={5:3.22170194466,5.5:3.10968257643,6:3.00948322049}
S3={4:11.324972345442,4.5:9.791354825896,5:8.541469592818,5.4:7.700741395263,6:6.694770372137,7:5.546740588227,7.9:4.865535429587}
S4={5:11.16955146069,5.08:10.92328625176,5.18:10.62517396931,5.28:10.33751363601,5.39:10.03294781779,5.5:9.740780942346,5.62:9.436286673533,5.75:9.123274702073,6:8.570119162751,6.6:7.481069794262,7:6.908310122774,7.5:6.321292761727,8:5.843296296642}
for nm,v in (('log(D-3)',lambda D:np.log(D-3)),('1/(D-2)',lambda D:1/(D-2)),('D',lambda D:D),('log(D-2)',lambda D:np.log(D-2))):
    for S,t,s in ((S3,'3 (from D>=5; known 11.324972)','c'),(S4,'4','')):
        D=np.array([d for d in S if d>=5],float); y=np.log([S[d] for d in D]); out=[]
        for k in (2,3,4,5):
            if k<len(D)-(s==''): c=np.polyfit(v(D),y,k); out.append(round(float(np.exp(np.polyval(c,v(4.)))),4))
        print(nm,'solution',t,'degree 2..',out)
D=[5,6,7]; q=[S4[d]/S3[d] for d in D]; print('ratio P4/P3 at D=5,6,7',q,'quadratic extrapolation to 4:',np.polyval(np.polyfit(D,q,2),4)*S3[4])
