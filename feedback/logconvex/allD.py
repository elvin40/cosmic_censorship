"""exact: powers P=v^delta (phi_v=v^(delta-1)), J(delta,D)=1-(eta+1)/(eta+2delta)*e/(e-1+3delta). limit delta->1/4: 1-((eta+1)/(eta+1/2))^2. exact q'(0) sign at rational D for one common polynomial"""
from expoly_min import poly;from chk_qprime import *
from qprime import J;import numpy as np
for D in (3.5,4,5,7,20):
    eta=D-3;e=(D-2)/2;print(D,'limit value',1-((eta+1)/(eta+.5))**2,'delta=.25+:',1-(eta+1)/(eta+.5)*e/(e-.25))
for D in ('13/4','7/2','4','9/2','5','6','7','8','12','20','100'):
    q=closed(poly((0,3,12,60),(100,488,317,6264)),fmpq(*map(int,D.split('/'))));print('polynomial, D =',D,'exact sign of q\'(0):',(q>0)-(q<0))
