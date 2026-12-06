"""O1 within employers that advertised in both Naukri 2015-17 and 2025, with occupation-mix held at the pooled mix."""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np
from skills_dict_v1 import SK1
GR=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
S=list(SK1); rng=np.random.default_rng(11)
a=pd.read_pickle('data/mat_naukri15_17.pkl'); b=pd.read_pickle('data/mat_naukri25.pkl')
def get(m):
    f=np.array(m['firm'],dtype=object); bl=np.array([x in ('','nan') for x in f]); return m['long'].astype(np.float32),np.array([GR.index(o) for o in m['occ']]),f,bl
Xa,oa,fa,ba=get(a); Xb,ob,fb,bb=get(b)
both=set(fa[~ba])&set(fb[~bb]); print('common firms',len(both))
ma=np.isin(fa,list(both))&~ba; mb=np.isin(fb,list(both))&~bb; print('ads',ma.sum(),mb.sum())
Xa,oa,fa=Xa[ma],oa[ma],fa[ma]; Xb,ob,fb=Xb[mb],ob[mb],fb[mb]
fl=sorted(both); fi={f:i for i,f in enumerate(fl)}; ia=np.array([fi[f] for f in fa]); ib=np.array([fi[f] for f in fb]); nf=len(fl)
pool=(np.bincount(oa,minlength=7)+np.bincount(ob,minlength=7)).astype(float); pool/=pool.sum()
def stat(wf):
    out=np.zeros(len(S))
    for X,o,i,sgn in ((Xa,oa,ia,-1),(Xb,ob,ib,1)):
        w=wf[i]; tot=0
        sh=np.zeros(len(S))
        for g in range(7):
            m=(o==g); 
            if w[m].sum()==0: continue
            sh+=pool[g]*(X[m]*w[m,None]).sum(0)/w[m].sum()
        out+=sgn*sh*100
    return out
base=stat(np.ones(nf)); bs=np.array([stat(np.bincount(rng.integers(0,nf,nf),minlength=nf).astype(float)) for _ in range(300)])
lo,hi=np.percentile(bs,[2.5,97.5],axis=0)
main=pd.read_csv('results/v3_o1_firmcluster.csv').set_index('skill')
df=pd.DataFrame({'skill':S,'d_pp_balanced':base,'ci_lo':lo,'ci_hi':hi,'d_pp_main':main.loc[S,'d_pp'].values}).round(2)
df['same_sign']=np.sign(df.d_pp_balanced)==np.sign(df.d_pp_main); df['sig']=(df.ci_lo>0)|(df.ci_hi<0)
df.to_csv('results/v3_o1_balanced_firms.csv',index=False)
print('same sign',df.same_sign.sum(),'of 27; significant',df.sig.sum(), 'corr',np.corrcoef(df.d_pp_balanced,df.d_pp_main)[0,1].round(3))
print(df.sort_values('d_pp_balanced').to_string())
