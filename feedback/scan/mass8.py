from mass import *
if __name__=='__main__':
    X=[(x,m) for x in (1.09,1.12,1.15,1.21,1.3) for m in (1e-5,1e-6,1e-7)]
    with Pool(8) as p:
        for a,o in zip(X,p.imap(j,[('L8',1200,.9945*x,1-m) for x,m in X],1)): print('L8 s/s* %.2f 1-mu %.0e'%a,o,flush=True)
