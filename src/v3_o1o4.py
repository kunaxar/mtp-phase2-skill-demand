"""O1 firm-clustered CIs (Naukri 2015-17 vs 2025, long text) and O4 leave-last-out backtest."""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np
from skills_dict_v1 import SK1
S=list(SK1.keys()); rng=np.random.default_rng(7)
a=pd.read_pickle('data/mat_naukri15_17.pkl'); b=pd.read_pickle('data/mat_naukri25.pkl')
def prep(m):
    X=m['long'].astype(np.float32); f=np.array(m['firm'],dtype=object)
    blank=np.array([x in ('','nan') for x in f]); f=np.where(blank,['~%d'%i for i in range(len(f))],f)
    fid,uni=pd.factorize(f); return X,fid,len(uni)
def clsum(X,fid,nf):
    s=np.zeros((nf,X.shape[1]),np.float64); np.add.at(s,fid,X); c=np.bincount(fid,minlength=nf).astype(float); return s,c
Xa,fa,na=prep(a); Xb,fb,nb=prep(b)
sa,ca=clsum(Xa,fa,na); sb,cb=clsum(Xb,fb,nb)
base=(Xb.mean(0)-Xa.mean(0))*100
B=1000; bs=np.zeros((B,len(S)))
for r in range(B):
    ia=rng.integers(0,na,na); ib=rng.integers(0,nb,nb)
    bs[r]=(sb[ib].sum(0)/cb[ib].sum()-sa[ia].sum(0)/ca[ia].sum())*100
lo,hi=np.percentile(bs,[2.5,97.5],axis=0)
iid=np.zeros((B,len(S)))
for r in range(B):
    ia=rng.integers(0,len(Xa),len(Xa)); ib=rng.integers(0,len(Xb),len(Xb)); iid[r]=(Xb[ib].mean(0)-Xa[ia].mean(0))*100
ilo,ihi=np.percentile(iid,[2.5,97.5],axis=0)
df=pd.DataFrame({'skill':S,'share_2015_17':Xa.mean(0)*100,'share_2025':Xb.mean(0)*100,'d_pp':base,'ci_lo_firmcluster':lo,'ci_hi_firmcluster':hi,'ci_lo_iid':ilo,'ci_hi_iid':ihi})
df['sig_firmcluster']=(df.ci_lo_firmcluster>0)|(df.ci_hi_firmcluster<0); df['sig_iid']=(df.ci_lo_iid>0)|(df.ci_hi_iid<0)
df['ci_width_ratio']=(df.ci_hi_firmcluster-df.ci_lo_firmcluster)/(df.ci_hi_iid-df.ci_lo_iid)
df.round(3).to_csv('results/v3_o1_firmcluster.csv',index=False)
print(len(a['occ']),len(b['occ']),'firms',na,nb,'sig iid',df.sig_iid.sum(),'sig cluster',df.sig_firmcluster.sum(),'median width ratio',df.ci_width_ratio.median().round(2))
print(df.sort_values('d_pp')[['skill','d_pp','ci_lo_firmcluster','ci_hi_firmcluster','sig_firmcluster']].round(2).to_string())
# O4 backtest
sp=pd.read_csv('results/v2_skill_path.csv'); sp=sp[(sp.family=='long')&sp.period.str.startswith('naukri')]
t={'naukri15_17':2016.3,'naukri_pre20':2019.95,'naukri_octdec20':2020.85,'naukri25':2025.7}
sp=sp[sp.period.isin(t)].assign(t=lambda d:d.period.map(t)).sort_values('t')
print(sp.period.tolist(), sp.n_ads.tolist())
sk=['cloud (aws/azure/gcp)','devops/docker/k8s','machine learning','generative AI/LLM','python','power bi/tableau']
sk=[s for s in sk if s in sp.columns]
rows=[]
for s in sk:
    y=sp[s].values; tt=sp.t.values; tr=slice(0,3); y3=y[tr]; t3=tt[tr]; ytrue=y[3]; t4=tt[3]
    last=y3[-1]; slope=np.polyfit(t3,y3,1); lin=np.polyval(slope,t4)
    out={'skill':s,'obs_last':ytrue,'last_value':last,'linear':lin}
    for nm,mult in [('logistic_low',1.5),('logistic_base',3),('logistic_high',6)]:
        K=max(y3.max()*mult,y3.max()+1); z=np.log(np.clip(y3,1e-3,None)/(K-np.clip(y3,1e-3,None)))
        c=np.polyfit(t3,z,1); p=K/(1+np.exp(-np.polyval(c,t4))); out[nm]=p
    rows.append(out)
bt=pd.DataFrame(rows)
for c in ['last_value','linear','logistic_low','logistic_base','logistic_high']: bt['err_'+c]=(bt[c]-bt.obs_last).abs()
bt.round(2).to_csv('results/v3_o4_leave_last_out.csv',index=False)
print(bt.round(2).to_string()); print(bt[[c for c in bt if c.startswith('err_')]].mean().round(2))
