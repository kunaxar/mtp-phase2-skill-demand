"""(1) Placebo event dates inside the Naukri 2016 sample vs Sept 2016 Jio/UPI date. (2) Naukri Dec 2024 vs Sept 2025 for software/data titles."""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, math
from prep import *; from skills_dict import SK
a=tag(load2016(trunc=350)); a=a[a.occ.isin(['software/IT','data/analytics','operations/management','finance/accounting','marketing/sales','HR/admin','education/teaching'])]
M=pd.DataFrame({k:a.txt.str.contains(rx,regex=True) for k,(rx,c) in SK.items()}).astype(float); M.index=a.index
def split(cut,gap_days=14,lo='2015-11-01',hi='2017-02-01'):
    c=pd.Timestamp(cut); pre=(a.t>=lo)&(a.t<c-pd.Timedelta(days=gap_days)); post=(a.t>=c+pd.Timedelta(days=gap_days))&(a.t<hi); return pre,post
def zs(pre,post):
    out={}
    for k in SK:
        x1,x2=M.loc[pre,k].sum(),M.loc[post,k].sum(); n1,n2=pre.sum(),post.sum(); p=(x1+x2)/(n1+n2); se=math.sqrt(p*(1-p)*(1/n1+1/n2)); out[k]=((x2/n2-x1/n1)/se if se else 0)
    return pd.Series(out)
rows=[]
for name,cut in [('placebo 2016-01-15','2016-01-15'),('placebo 2016-03-01','2016-03-01'),('placebo 2016-05-01','2016-05-01'),('placebo 2016-07-01','2016-07-01'),('Jio4G 2016-09-05','2016-09-05'),('placebo 2016-11-15','2016-11-15')]:
    pre,post=split(cut); 
    if pre.sum()<500 or post.sum()<500: rows.append(dict(split=name,n_pre=int(pre.sum()),n_post=int(post.sum()),note='too few ads')); continue
    z=zs(pre,post); rows.append(dict(split=name,n_pre=int(pre.sum()),n_post=int(post.sum()),max_abs_z=round(z.abs().max(),1),n_sig_bonf=int((z.abs()>2.99).sum()),cloud_z=round(z['cloud (aws/azure/gcp)'],1),sap_z=round(z['sap/erp'],1),ml_z=round(z['machine learning'],1)))
pd.DataFrame(rows).to_csv('results/placebo_splits_2016.csv',index=False); print(pd.DataFrame(rows).to_string(index=False))
# within-source 2024 vs 2025 (software/data titles only)
import json
d24=pd.concat([pd.read_json(f,lines=True) for f in ['data/nk_ds.jsonl','data/nk_se.jsonl']]).drop_duplicates('jobId')
d24['t']=pd.to_datetime(d24.createdDate,errors='coerce'); d24=d24[d24.t>='2024-12-01']
d24['txt']=(d24.title.fillna('')+' '+d24.jobDescription.fillna('')+' '+d24.tagsAndSkills.fillna('').astype(str).str.replace(r"[\[\]']",'',regex=True)).map(clean); d24['occ']=d24.title.map(group)
b=tag(load2025()); 
print(len(d24), d24.t.min(), d24.t.max())
def sh(df): return pd.DataFrame({k:df.txt.str.contains(rx,regex=True) for k,(rx,c) in SK.items()}).astype(float)
A=d24[d24.occ.isin(['software/IT','data/analytics'])]; B=b[b.occ.isin(['software/IT','data/analytics'])]
Sa,Sb=sh(A),sh(B); r=[]
for k in SK:
    n1,n2=len(A),len(B); x1,x2=Sa[k].sum(),Sb[k].sum(); p=(x1+x2)/(n1+n2); se=math.sqrt(p*(1-p)*(1/n1+1/n2)); r.append(dict(skill=k,dec2024=100*x1/n1,sep2025=100*x2/n2,diff_pp=100*(x2/n2-x1/n1),z=(x2/n2-x1/n1)/se if se else 0))
r=pd.DataFrame(r).sort_values('diff_pp'); r.round(2).to_csv('results/naukri_dec2024_vs_sep2025_tech.csv',index=False); print('n',len(A),len(B)); print(r.round(2).to_string(index=False))
print('desc len medians',A.txt.str.len().median(),B.txt.str.len().median())
