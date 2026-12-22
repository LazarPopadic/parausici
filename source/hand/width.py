# -*- coding: utf-8 -*-
"""How wide is his line? 2*area/perimeter for every traced name, and the same for my pen letters."""
import json, io, sys
import numpy as np
sys.path.insert(0,"hand")
from look import loops
def meas(L):
    A=P=0
    for c in L:
        p=np.array(c); q=np.roll(p,-1,0); A+=np.sum(p[:,0]*q[:,1]-q[:,0]*p[:,1])/2; P+=np.hypot(*(q-p).T).sum()
    return 2*abs(A)/P, abs(A), P
n=json.load(io.open("ink/clean.json",encoding="utf8"))
def signed(L):
    # even-odd: outer loops positive, holes negative by containment is hard; use traced orientation (marching squares keeps ink on one side)
    return L
W={}
for k,v in n.items():
    w,a,p=meas(loops(v["d"])); W[k]=round(w,2)
print("his line:",W); print("median",np.median(list(W.values())))
G=json.load(open("hand/alpha.json"))
print("letters:",{k:[round(meas(L)[0],2) for L in v] for k,v in G.items()})
