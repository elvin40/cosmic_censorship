"""Rigorous enclosure (Arb) of <a>=1-2 pi mu/K and e=K/(2 pi mu)-1 for solution 1 from the RT bounds |K-K0|<=1e-80, |mu-mu0|<=1e-80 (arXiv:1203.3766, main result)."""
import flint; from flint import arb; flint.ctx.prec=400; S=arb(10)**-80
K=(arb('17227262011139106749857559727881918622210'+'3458805781088634788403570540271455648855')*S)+arb(0,1)*S
mu=(arb('1683070789634499695101349790428574207210'+'0199080892966476395293134873313662587505')*S)+arb(0,1)*S
assert float(K)>1.7 and .168<float(mu)<.169
a=1-2*arb.pi()*mu/K; e=K/(2*arb.pi()*mu)-1; print('P=2K',(2*K).str(85)); print('<a>',a.str(85)); print('e  ',e.str(85)); assert abs(float(a)-.3861447)<1e-7
