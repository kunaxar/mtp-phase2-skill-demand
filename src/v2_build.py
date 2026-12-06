"""Build per-period skill indicator matrices (27 skill groups) for white-collar-mapped ads. Usage: v2_build.py PERIOD"""
import sys, warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np
from skills_dict_v1 import SK1; from occupation_rules import group
WC=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
CAP=10**9
def sel(A,p):
    s=A.src
    if p=='naukri15_17': d=A[s=='naukri2015_17']
    elif p=='monster19': d=A[s=='monster2019']
    elif p=='naukri_pre20':
        d=A[s.isin(['naukri2020_FebJun','naukri2020_JanMar'])&(A.t>='2019-12-01')&(A.t<='2020-03-10')]
        d=d.assign(k=d.title.astype(str)+d.d350.astype(str).str[:150]+d.t.astype(str)).drop_duplicates('k')
    elif p=='naukri_octdec20': d=A[(s=='naukri2020_OctDec')&(A.t>='2020-09-15')]
    elif p=='indeed20': d=A[(s=='indeed2020_NovDec')&(A.t>='2020-10-01')]
    elif p=='indeed21': d=A[s.isin(['indeed2021_AprJun','indeed2021_JulSep'])]
    elif p=='naukri23': d=A[s=='naukri2023_Mar']
    elif p=='linkedin23': d=A[s=='linkedin2023_24']
    elif p=='naukri25': d=A[s=='naukri2025']
    elif p=='naukri23apr': d=A[s=='naukri2023_Apr']
    elif p=='naukri24jan': d=A[s=='naukri2024_Jan']
    elif p=='naukri22may': d=A[s=='naukri2022_May']
    elif p=='monster21': d=A[s=='monster2021']
    elif p=='naukri24jun': d=A[s=='naukri2024_Jun']
    return d
p=sys.argv[1]
A=pd.read_pickle('data/panel_new.pkl' if p in ('naukri23apr','naukri24jan','naukri24jun','naukri22may','monster21') else 'data/panel.pkl'); d=sel(A,p).copy(); del A
d['occ']=d.title.map(group); d=d[d.occ.isin(WC)]
nraw=len(d)
if len(d)>CAP: d=d.sample(CAP,random_state=1)
ti=d.title.astype(str).str.lower(); body=d.d350.astype(str).str.lower()
out={'occ':d.occ.values,'n_wc_total':nraw}
for fam,txt in [('long',ti+' '+body),('short',ti+' '+body.str.slice(0,90))]:
    out[fam]=np.column_stack([txt.str.contains(rx,regex=True).values for k,(rx,c) in SK1.items()]).astype(np.uint8)
out['skills']=list(SK1.keys()); out['tags']=d.tags.values; out['firm']=d.firm.values; out['dept']=d.dept.values; out['t']=d.t.values
pd.to_pickle(out,f'data/mat_{p}.pkl'); print(p,len(d),nraw)
