"""Tightened rules for the six weakest dictionary groups: change 2015-17 -> 2025 under original vs strict rules, plus a fresh draw for hand-checking."""
import re,sys,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'src')
import pandas as pd, numpy as np
from skills_dict_v1 import SK1; from occupation_rules import group
STRICT={'tally/gst':r'\btally\s*(?:erp|prime|9|software)|\btally\b(?=\s*[,/&)])|\btally\b(?=\s+(?:and|&)\s+(?:sap|gst|excel))|\bgst\b',
'communication':r'communication skill|(?:excellent|good|strong|effective|written|verbal|oral)\s+(?:and\s+\w+\s+)?communication',
'leadership/team mgmt':r'leadership|team management|people management|team lead\b',
'project/product mgmt':r'project management|product management|\bpmp\b|project manager|product manager',
'RPA/automation':r'\brpa\b|robotic process|ui ?path|automation anywhere|blue prism|process automation',
'5G/IoT/telecom tech':r'\b5g\b|\biot\b|internet of things|\blte\b|telecom (?:network|engineer)'}
WC=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
A=pd.read_pickle('data/panel.pkl'); rng=np.random.default_rng(99); D={}
for nm,src in [('a','naukri2015_17'),('b','naukri2025')]:
    d=A[A.src==src].copy(); d['occ']=d.title.map(group); d=d[d.occ.isin(WC)]
    d['txt']=(d.title.astype(str)+' '+d.d350.astype(str)).str.lower(); D[nm]=d
del A
def prep(d):
    f=np.where(d.firm.astype(str).isin(['','nan']),['~%d'%i for i in range(len(d))],d.firm.astype(str)); return pd.factorize(f)[0]
F={k:prep(v) for k,v in D.items()}
def cl(m,f): return np.bincount(f,weights=m),np.bincount(f).astype(float)
rows=[];draw=[]
for k,strict in STRICT.items():
    r={'skill':k}
    for lab,pat in [('orig',SK1[k][0]),('strict',strict)]:
        pr=re.compile(pat,re.I); ms={nm:D[nm].txt.map(lambda t:bool(pr.search(t))).values for nm in D}
        (s0,c0),(s1,c1)=cl(ms['a'],F['a']),cl(ms['b'],F['b'])
        bs=[];n0=len(s0);n1=len(s1)
        for _ in range(500):
            a=rng.integers(0,n0,n0);b=rng.integers(0,n1,n1);bs.append((s1[b].sum()/c1[b].sum()-s0[a].sum()/c0[a].sum())*100)
        r[lab+'_2015_17']=ms['a'].mean()*100; r[lab+'_2025']=ms['b'].mean()*100; r[lab+'_d_pp']=r[lab+'_2025']-r[lab+'_2015_17']; r[lab+'_lo'],r[lab+'_hi']=np.percentile(bs,[2.5,97.5])
        if lab=='strict':
            for nm in D:
                idx=np.where(ms[nm])[0]
                for j in rng.choice(idx,3,replace=False):
                    t=D[nm].txt.values[j]; mm=pr.search(t); draw.append((k,'2015-17' if nm=='a' else '2025',t[max(0,mm.start()-70):mm.end()+60]))
    rows.append(r)
R=pd.DataFrame(rows).round(2); R.to_csv('results/v3_strict_rules.csv',index=False); print(R.to_string())
pd.DataFrame(draw,columns=['skill','period','context']).to_csv('/tmp/strict_draw.csv',index=False)
for i,(s,p,c) in enumerate(draw): print(i,s,p,'|',c)
