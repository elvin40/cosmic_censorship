from strong2 import *
S=[0,2,3,4,5]
PRS=[6*i+j for i in S for j in S if (i,j)!=(5,5)]
sel=lambda I:np.eye(6,dtype=int)[I]
nn=[('P','e',0)]+[(x,y,j) for x,y in itertools.combinations_with_replacement(('e','m','s0','s1'),2) for j in (0,1) if (x,y,j)!=('e','e',1)]
def mk(PR0=PRS,PR1=PRS,Zq=('P1','e0','e1','s00','s01','s10','s11'),sub=None,nn=nn):
    sb={z:sel(S) for z in Zq};sb['P1']=sel([3,4,5]);sb.update(sub or {})
    return build(I0=PR0,I1=PR1,Zq=Zq,nn=nn,sub=sb)
if __name__=='__main__':
    np.set_printoptions(precision=3,suppress=True,linewidth=200)
    p=mk();best=None
    for k in (Fr(1,200),Fr(1,100),Fr(1,50),Fr(1,30)):
        t=time.time();q=p.solve({(0,'P','s1'):-k},margin=True,bound=100);print(k,None if q is None else q[:2],time.time()-t,flush=True)
        if q and q[2] is not None:
            z=q[2]
            for i,B in enumerate(p.blocks):
                w,Y=np.linalg.eigh(z[B]);pass
                for j in range(len(w)):
                    pass
            for den in (10**3,10**4,10**6):
                zz=p.exact(z,{(0,'P','s1'):-k},den);v=p.verify(zz) if zz else 'no';print('  den',den,v,flush=True)
                if v=='OK':pickle.dump((k,zz,p.names),open('strong2_%s.pkl'%str(k).replace('/','_'),'wb'));break
