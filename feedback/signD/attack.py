from corr import *
OUT3=HERE+'/attack.jsonl'
if __name__=='__main__':
    J=[('long %g %g %g'%(f,A,x),None,d) for d in (.035,.022) for f,A,x in ((3,3,0),(3,2.4,0),(3,4,0),(3,2.4,.4),(4,3,0),(4,4,0),(4,2.4,.3),(6,3,0),(1.5,2.4,0),(1.5,2,.3),(2,2.4,.2),(2.5,3,0))]
    with Pool(3) as p:
        for r in p.imap_unordered(job,J,1): open(OUT3,'a').write(json.dumps(r)+'\n')
