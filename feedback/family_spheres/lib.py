import ctypes as ct, numpy as np, os
L=ct.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sph.dylib')); D=ct.c_double; P=ct.POINTER(D); I=ct.c_int
L.segN.argtypes=[I,P,I,D,P,P,I,ct.c_long,P]; L.capG.argtypes=[I,P,I,P,I,P,ct.c_long,P]; L.pathG.argtypes=[I,P,D,ct.c_long,P]
L.fN.argtypes=[I,D,D,I,D,D,P,P,I,I,P,P]; L.fG.argtypes=[I,D,D,I,P,I,P,I,P,P,P]; L.info.argtypes=[I,D,D,I,P]
def _p(v): return v.ctypes.data_as(P)
def ar(v): return np.array(v,dtype=float).ravel()
def segN(ch,box,st,sg,Y0,Y1,nm,maxc=20000):
    a,b,c,o=ar(box),ar(Y0),ar(Y1),np.zeros(4); r=L.segN(ch,_p(a),st,sg,_p(b),_p(c),nm,maxc,_p(o)); return r,o
def capG(ch,box,mid,y,nm,z,maxc=60000):
    a,b,c,o=ar(box),ar(y),ar(z),np.zeros(4); r=L.capG(ch,_p(a),mid,_p(b),nm,_p(c),maxc,_p(o)); return r,o
def pathG(ch,box,sc,maxc=60000):
    a,o=ar(box),np.zeros(4); r=L.pathG(ch,_p(a),sc,maxc,_p(o)); return r,o
def fN(ch,e,k,st,sg,lam,Y0,Y1,nm,ph):
    b,c,ph=ar(Y0),ar(Y1),ar(ph); o=np.zeros(4*len(ph)); L.fN(ch,e,k,st,sg,lam,_p(b),_p(c),nm,len(ph),_p(ph),_p(o)); return o.reshape(-1,4)
def fG(ch,e,k,mid,y,nm,z,R,ph):
    y,z=ar(y),ar(z); R,ph=(ar(v) for v in np.broadcast_arrays(R,ph)); o=np.zeros(7*len(ph)); L.fG(ch,e,k,mid,_p(y),nm,_p(z),len(ph),_p(R),_p(ph),_p(o)); return o.reshape(-1,7)
def info(ch,e,k,mid): o=np.zeros(13); L.info(ch,e,k,mid,_p(o)); return o

L.stdcap.argtypes=[I,P,I,ct.c_long,P]; L.fcap.argtypes=[I,D,D,I,I,I,P,P,P,P]
def stdcap(ch,box,mid,maxc=60000):
    a,o=ar(box),np.zeros(4); r=L.stdcap(ch,_p(a),mid,maxc,_p(o)); return r,o
def fcap(ch,e,k,mid,reg,x,om,ph):
    x,om,ph=(ar(v) for v in np.broadcast_arrays(x,om,ph)); o=np.zeros(7*len(x)); L.fcap(ch,e,k,mid,reg,len(x),_p(x),_p(om),_p(ph),_p(o)); return o.reshape(-1,7)

L.segAD.argtypes=[I,P,I,D,P,P,I,ct.c_long,I,P,P]
def segAD(ch,box,st,sg,Y0,Y1,nm,maxc=3000,dep=3):
    a,b,c,o,t=ar(box),ar(Y0),ar(Y1),np.zeros(4),np.zeros(2); r=L.segAD(ch,_p(a),st,sg,_p(b),_p(c),nm,maxc,dep,_p(o),_p(t)); return r,o,t
