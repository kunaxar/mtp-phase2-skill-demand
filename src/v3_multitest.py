"""Bonferroni and Holm adjustment across the six events (regression post x exposed, employer-clustered SE, normal approximation)."""
import pandas as pd, numpy as np
from math import erfc, sqrt
r=pd.read_csv('results/v3_regression.csv'); r=r[r.term.str.startswith('post x exposed')&r.exposure.str.startswith('digital')].copy()
r['z']=r.coef/r.se; r['p']=[erfc(abs(z)/sqrt(2)) for z in r.z]; m=len(r)
r['p_bonferroni']=(r.p*m).clip(upper=1)
o=r.p.sort_values().index; h={}; run=0
for k,i in enumerate(o): run=max(run,min(1,(m-k)*r.p[i])); h[i]=run
r['p_holm']=pd.Series(h)
r[['event','coef','se','z','p','p_bonferroni','p_holm']].round(4).to_csv('results/v3_multiple_testing.csv',index=False)
print(r[['event','coef','se','z','p','p_bonferroni','p_holm']].round(4).to_string())
