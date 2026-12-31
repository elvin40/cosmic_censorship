from corr import *
OUT2=HERE+'/strong.jsonl'
if __name__=='__main__':
    J=[('long %g %g %g'%(f,A,x),None,d) for d in (.025,.017) for f,A,x in ((1,4,0),(.5,2,0),(.5,3,0),(.5,2.4,0),(1,3,0),(1,2.4,0),(2,4,0),(2,2.4,0),(2,2,.4),(2,3,0),(3,2.4,0),(3,3,0))]
    with Pool(4) as p:
        for r in p.imap_unordered(job,J,1): open(OUT2,'a').write(json.dumps(r)+'\n'); print({k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()},flush=True)
