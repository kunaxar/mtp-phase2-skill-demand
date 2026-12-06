"""RQ1/RQ2: same-platform (Naukri) comparison, Nov 2015-Jan 2017 vs Sept 2025, white-collar mapped titles only."""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, math, re
from prep import *; from skills_dict import SK
import sys
V=sys.argv[1] if len(sys.argv)>1 else 'full'
if V=='full': a=tag(load2016()); b=tag(load2025())
else: a=tag(load2016(trunc=int(V))); b=tag(load2025(tags=False)); b['txt']=b.txt.str.slice(0,int(V)+60)
sfx='' if V=='full' else '_len'+V
WC=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
a=a[a.occ.isin(WC)]; b=b[b.occ.isin(WC)]
print('white-collar ads 2016',len(a),'2025',len(b))
def M(df): return pd.DataFrame({k:df.txt.str.contains(rx,regex=True) for k,(rx,c) in SK.items()}).astype(float)
Ma,Mb=M(a),M(b); Ma.index=a.index; 
rows=[]
for k in SK:
    n1,n2=len(a),len(b); x1,x2=Ma[k].sum(),Mb[k].sum(); p1,p2=x1/n1,x2/n2; p=(x1+x2)/(n1+n2); se=math.sqrt(p*(1-p)*(1/n1+1/n2)); z=(p2-p1)/se if se else 0
    se2=math.sqrt(p1*(1-p1)/n1+p2*(1-p2)/n2)
    rows.append(dict(skill=k,cat=SK[k][1],share2016=100*p1,share2025=100*p2,diff_pp=100*(p2-p1),ci_lo=100*(p2-p1-1.96*se2),ci_hi=100*(p2-p1+1.96*se2),z=z))
r=pd.DataFrame(rows).sort_values('diff_pp',ascending=False); r['bonf_sig']=r.z.abs()>2.99
r.round(2).to_csv('results/skill_change_overall_2016_2025'+sfx+'.csv',index=False); print(r.round(2).to_string(index=False))
# occupation change index (cosine distance)
def cosd(u,v): return 1-u@v/(np.linalg.norm(u)*np.linalg.norm(v))
rng=np.random.default_rng(1); o=[]
for g in WC:
    ia=Ma[a.occ==g].values; ib=Mb[b.occ==g].values
    d=cosd(ia.mean(0),ib.mean(0)); bs=[]
    for _ in range(200):
        sa=ia[rng.integers(0,len(ia),len(ia))].mean(0); sb=ib[rng.integers(0,len(ib),len(ib))].mean(0); bs.append(cosd(sa,sb))
    o.append(dict(occupation=g,n2016=len(ia),n2025=len(ib),change_index=d,lo=np.percentile(bs,2.5),hi=np.percentile(bs,97.5)))
o=pd.DataFrame(o).sort_values('change_index',ascending=False); o.round(4).to_csv('results/occupation_change_index'+sfx+'.csv',index=False); print(o.round(4).to_string(index=False))
# per occupation top movers
tm=[]
for g in WC:
    ia=Ma[a.occ==g].mean(); ib=Mb[b.occ==g].mean(); d=(ib-ia)*100
    for k in d.sort_values().index[[0,1,-2,-1]]: tm.append(dict(occupation=g,skill=k,s2016=100*ia[k],s2025=100*ib[k],diff_pp=d[k]))
pd.DataFrame(tm).round(2).to_csv('results/occupation_top_movers'+sfx+'.csv',index=False)
# GenAI by occupation 2025
print(b.assign(g=Mb['generative AI/LLM']).groupby('occ').g.mean().mul(100).round(2).to_dict()); print('GenAI 2016 matches',Ma['generative AI/LLM'].sum())
# description-length control: median length
print(a.txt.str.len().median(), b.txt.str.len().median())
