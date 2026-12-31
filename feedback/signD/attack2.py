from corr import *
OUT3=HERE+'/attack2.jsonl'
if __name__=='__main__':
    J=[('long %g %g %g'%(f,A,x),None,d) for d in (.05,.035) for f,A,x in ((3,2.4,.6),(3,2.4,.8),(3,2.8,.4),(3,2,.6),(4,2.4,.6),(4,3,.4),(4,2,.8),(2.5,2,.6),(2.5,2.4,.4),(6,2.4,.6),(6,3,.3),(2,1.8,.6))]
    with Pool(3) as p:
        for r in p.imap_unordered(job,J,1): open(OUT3,'a').write(json.dumps(r)+'\n')
