"""Recall probe and validated dictionary expansion (4 candidate groups from the uncovered-token probe)."""
import re,sys,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'src')
import pandas as pd, numpy as np
from skills_dict_v1 import SK1; from occupation_rules import group
NEW={'.net/c#':r'(\.net\b|\bdot ?net\b|\bc#|\basp\.net\b)','software testing/qa':r'\b(selenium|test automation|manual testing|automation testing|qa engineer|test cases?|software testing|quality assurance engineer)\b','networking':r'\b(cisco|ccna|ccnp|tcp/ip|lan/wan|firewalls?|network engineer|network administrator)\b','servicenow/itsm':r'\b(servicenow|itsm|itil)\b'}
WC=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
A=pd.read_pickle('data/panel.pkl')
ROWS=[];res=[];rng=np.random.default_rng(3)
out={}
for nm,src in [('2015-17','naukri2015_17'),('2025','naukri2025')]:
    d=A[A.src==src].copy(); d['occ']=d.title.map(group); d=d[d.occ.isin(WC)]
    d['txt']=(d.title.astype(str)+' '+d.d350.astype(str)).str.lower(); out[nm]=d
    allpat=[re.compile(v[0],re.I) for v in SK1.values()]
    it=d[d.occ.isin(['software/IT','data/analytics'])]
    cov=np.mean([any(p.search(t) for p in allpat) for t in it.txt]); print(nm,'n',len(d),'IT/data n',len(it),'share with >=1 of 27 skills',round(cov,3))
firm=lambda d:d.firm.astype(str)
for k,p in NEW.items():
    pr=re.compile(p,re.I); row={'skill':k}
    for nm,d in [(k_,v_) for k_,v_ in out.items() if k_ in ('2015-17','2025')]:
        m=d.txt.map(lambda t:bool(pr.search(t))).values; row['share_'+nm]=m.mean()*100
        # firm bootstrap
        f=pd.factorize(np.where(d.firm.astype(str).isin(['','nan']),['~%d'%i for i in range(len(d))],d.firm.astype(str)))[0]
        s=np.bincount(f,weights=m); c=np.bincount(f).astype(float); row['_s'+nm]=(s,c)
        # hand-check sample
        idx=np.where(m)[0]; pick=rng.choice(idx,min(12,len(idx)),replace=False) if len(idx) else []
        for j in pick: res.append({'skill':k,'period':nm,'ad_text':d.txt.iloc[j][:260],'match':pr.search(d.txt.iloc[j]).group(0)})
    bs=[]
    (s0,c0),(s1,c1)=row['_s2015-17'],row['_s2025']
    for r in range(1000):
        a=rng.integers(0,len(s0),len(s0));b=rng.integers(0,len(s1),len(s1)); bs.append((s1[b].sum()/c1[b].sum()-s0[a].sum()/c0[a].sum())*100)
    row['d_pp']=row['share_2025']-row['share_2015-17']; row['ci_lo'],row['ci_hi']=np.percentile(bs,[2.5,97.5])
    for kk in ['_s2015-17','_s2025']: del row[kk]
    print({k_:(round(v,2) if isinstance(v,float) else v) for k_,v in row.items()}); res.append(None); ROWS.append(row)
pd.DataFrame(ROWS).round(3).to_csv('results/v3_dictionary_expansion.csv',index=False)
pd.DataFrame([r for r in res if r]).to_csv('results/v3_expansion_handcheck.csv',index=False)
