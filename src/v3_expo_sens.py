"""Sensitivity of the COVID (Naukri) DiD to the exposure definition: top-k digital-intensity groups, and leave-one-group-out from the top-3."""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np
from skills_dict_v1 import SK1
GR=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
S=list(SK1); TECH=[i for i,s in enumerate(S) if SK1[s][1] in ('IT','data/AI')]
sk=['remote/hybrid work','collaboration tools','cloud (aws/azure/gcp)','e-commerce','digital marketing/seo']; evi=[S.index(x) for x in sk]
a=pd.read_pickle('data/mat_naukri_pre20.pkl'); b=pd.read_pickle('data/mat_naukri_octdec20.pkl')
X=np.vstack([a['long'],b['long']]).astype(np.float32); per=np.r_[np.zeros(len(a['occ'])),np.ones(len(b['occ']))].astype(int)
oi=np.array([GR.index(o) for o in np.r_[a['occ'],b['occ']]]); firm=np.r_[a['firm'],b['firm']].astype(object)
blank=np.array([f in ('','nan') for f in firm]); uid=np.where(blank,['~%d'%i for i in range(len(firm))],firm); fid,uni=pd.factorize(uid); nf=len(uni)
idx=X[:,evi].mean(1)
# pre-period digital intensity from earlier definition: Naukri 2019-20 pre sample
di=np.array([X[(per==0)&(oi==i)][:,TECH].mean() for i in range(7)]); order=list(np.argsort(-di)); print('order',[GR[i] for i in order])
rng=np.random.default_rng(5)
def did(exset,f=None):
    ex=np.isin(oi,exset); 
    def cell(m,w=None):
        return np.bincount(f if f is not None else fid,weights=idx*m,minlength=nf),np.bincount(f if f is not None else fid,weights=m.astype(float),minlength=nf)
    cs=[cell((ex==e)&(per==p)) for e in (1,0) for p in (0,1)]
    return cs
def est(cs,w):
    v=[(c[0]*w).sum()/(c[1]*w).sum() for c in cs]; return ((v[1]-v[0])-(v[3]-v[2]))*100
rows=[]
defs={'top-2':order[:2],'top-3 (main)':order[:3],'top-4':order[:4]}
for g in order[:3]: defs['top-3 without '+GR[g]]=[x for x in order[:3] if x!=g]
for nm,exs in defs.items():
    cs=did(exs); one=np.ones(nf); base=est(cs,one)
    bs=[est(cs,np.bincount(rng.integers(0,nf,nf),minlength=nf).astype(float)) for _ in range(500)]
    rows.append({'exposed groups':nm,'which':', '.join(GR[i] for i in exs),'did_pp':round(base,2),'ci_lo':round(np.percentile(bs,2.5),2),'ci_hi':round(np.percentile(bs,97.5),2)})
    print(rows[-1])
pd.DataFrame(rows).to_csv('results/v3_exposure_sensitivity_covid_naukri.csv',index=False)
