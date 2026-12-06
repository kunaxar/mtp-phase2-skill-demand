"""v3 robustness for O3: uncapped samples, firm-clustered bootstrap, occupation-mix reweighting, balanced-firm design, OLS with occupation FE and firm-clustered SE.
Usage: v3_robust.py EVENT_INDEX   (0..5; see EV). Appends to results/v3_*.csv"""
import sys, warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np
from skills_dict_v1 import SK1
GR=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
S=list(SK1.keys()); si={s:i for i,s in enumerate(S)}
TECH=[i for i,s in enumerate(S) if SK1[s][1] in ('IT','data/AI')]
EV=[('GST Jul 2017',['tally/gst','sap/erp','payments/upi/fintech'],'naukri15_17','naukri_pre20','long'),
('COVID Mar 2020 (Naukri)',['remote/hybrid work','collaboration tools','cloud (aws/azure/gcp)','e-commerce','digital marketing/seo'],'naukri_pre20','naukri_octdec20','long'),
('COVID Mar 2020 (Indeed)',['remote/hybrid work','collaboration tools','cloud (aws/azure/gcp)','e-commerce','digital marketing/seo'],'indeed20','indeed21','long'),
('5G Oct 2022',['5G/IoT/telecom tech','cybersecurity','cloud (aws/azure/gcp)'],'naukri_octdec20','naukri23','short'),
('ChatGPT Nov 2022',['generative AI/LLM','machine learning'],'naukri_octdec20','naukri23','short'),
('ChatGPT (to Sep 2025)',['generative AI/LLM','machine learning'],'naukri_octdec20','naukri25','short')]
k=int(sys.argv[1]); ev,sk,p0,p1,fam=EV[k]; REPS=int(sys.argv[2]) if len(sys.argv)>2 else 150
rng=np.random.default_rng(100+k)
a=pd.read_pickle(f'data/mat_{p0}.pkl'); b=pd.read_pickle(f'data/mat_{p1}.pkl')
X=np.vstack([a[fam],b[fam]]).astype(np.float32); per=np.r_[np.zeros(len(a['occ'])),np.ones(len(b['occ']))].astype(int)
occ=np.r_[a['occ'],b['occ']]; oi=np.array([GR.index(o) for o in occ]); firm=np.r_[a['firm'],b['firm']].astype(object)
n=len(per)
blank=np.array([f=='' or f=='nan' for f in firm]); uid=np.where(blank,['~%d'%i for i in range(n)],firm)
fid=pd.factorize(uid)[0]; nf=fid.max()+1
# firms in both periods
f0=set(fid[(per==0)&~blank]); f1=set(fid[(per==1)&~blank]); both=np.array(sorted(f0&f1))
bal=np.isin(fid,both)&~blank
# exposure definitions
di={g:X[(per==0)&(oi==i)][:,TECH].mean() for i,g in enumerate(GR)}
expo_defs={'digital-intensity top3':sorted(di,key=di.get,reverse=True)[:3]}
if ev.startswith('ChatGPT'):
    ao=pd.read_csv('results/v2_aioe_by_group.csv').set_index('group').aioe_mean
    expo_defs['AIOE top3']=list(ao.sort_values(ascending=False).index[:3])
evi=[si[s] for s in sk]
def dd(w,ex,mask,reweight):
    # weighted DiD for all 27 skills; returns vec and per-occupation change in event index
    W=w*mask; 
    if reweight:
        W=W.copy()
        for e in (0,1):
            sel=(ex==e)
            pre=np.bincount(oi[sel&(per==0)],weights=W[sel&(per==0)],minlength=7); post=np.bincount(oi[sel&(per==1)],weights=W[sel&(per==1)],minlength=7)
            pre=pre/max(pre.sum(),1e-9); post=post/max(post.sum(),1e-9)
            fac=np.where(post>0,pre/np.where(post>0,post,1),0)
            idx=sel&(per==1); W[idx]=W[idx]*fac[oi[idx]]
    m={}
    for p in (0,1):
        for e in (0,1):
            c=(per==p)&(ex==e)&(W>0); ww=W[c]; m[(p,e)]=(ww@X[c])/max(ww.sum(),1e-9)
    return ((m[(1,1)]-m[(0,1)])-(m[(1,0)]-m[(0,0)]))*100
def occchg(w,mask):
    W=w*mask; out=[]
    for i in range(7):
        r=[]
        for p in (0,1):
            c=(per==p)&(oi==i)&(W>0); ww=W[c]; r.append((ww@X[c][:,evi]).sum()/max(ww.sum(),1e-9)/len(evi) if ww.sum()>0 else np.nan)
        out.append((r[1]-r[0])*100)
    return np.array(out)
rows=[];orows=[];rr=[]
ones=np.ones(n)
for dn,exg in expo_defs.items():
    ex=np.isin(occ,exg).astype(int)
    for est,mask,rw in [('baseline',np.ones(n),False),('occupation-mix reweighted',np.ones(n),True),('balanced firms only',bal.astype(float),False),('balanced firms + reweighted',bal.astype(float),True)]:
        pt=dd(ones,ex,mask,rw); stat=pt[evi].mean()
        bs=[];
        for _ in range(REPS):
            w=np.bincount(rng.integers(0,nf,nf),minlength=nf)[fid].astype(float)
            bs.append(dd(w,ex,mask,rw)[evi].mean())
        null=[pt[rng.choice(27,len(sk),replace=False)].mean() for _ in range(5000)]
        rows.append(dict(event=ev,exposure=dn,estimator=est,pre=p0,post=p1,family=fam,n_pre=int(((per==0)&(mask>0)).sum()),n_post=int(((per==1)&(mask>0)).sum()),
          n_firms=int(len(np.unique(fid[mask>0]))),did_pp=round(stat,2),ci_lo=round(np.percentile(bs,2.5),2),ci_hi=round(np.percentile(bs,97.5),2),pctile_random_skill_sets=int(np.mean(np.array(null)<stat)*100)))
    # OLS with occupation FE, firm-clustered SE: y = mean event skill indicator (x100)
    y=X[:,evi].mean(1)*100; D=np.column_stack([np.ones(n),per,per*ex]+[(oi==i).astype(float) for i in range(1,7)])
    # exposure collinear with occupation FE -> drop automatically via lstsq rank; use pinv-safe approach: remove columns of occupation dummies that make exposure redundant is not needed since exposure main effect is not in model
    beta=np.linalg.lstsq(D,y,rcond=None)[0]; e=y-D@beta
    XtXi=np.linalg.pinv(D.T@D); meat=np.zeros((D.shape[1],D.shape[1]))
    order=np.argsort(fid); g=fid[order]; Ds=D[order]*e[order][:,None]; cuts=np.r_[0,np.nonzero(np.diff(g))[0]+1]; sums=np.add.reduceat(Ds,cuts,axis=0)
    meat=sums.T@sums; G=len(cuts); cr=G/(G-1)*(n-1)/(n-D.shape[1]); V=cr*XtXi@meat@XtXi; se=np.sqrt(np.diag(V))
    rr.append(dict(event=ev,exposure=dn,term='post x exposed (event-skill index, pp)',coef=round(beta[2],2),se=round(se[2],2),lo=round(beta[2]-1.96*se[2],2),hi=round(beta[2]+1.96*se[2],2),firms=G,n=n))
    rr.append(dict(event=ev,exposure=dn,term='post (all groups, pp)',coef=round(beta[1],2),se=round(se[1],2),lo=round(beta[1]-1.96*se[1],2),hi=round(beta[1]+1.96*se[1],2),firms=G,n=n))
# occupation-level changes with firm-cluster CI
pt=occchg(ones,ones); bs=[]
for _ in range(REPS):
    w=np.bincount(rng.integers(0,nf,nf),minlength=nf)[fid].astype(float); bs.append(occchg(w,ones))
bs=np.array(bs)
for i,g in enumerate(GR): orows.append(dict(event=ev,group=g,change_in_event_skill_index_pp=round(pt[i],2),ci_lo=round(np.nanpercentile(bs[:,i],2.5),2),ci_hi=round(np.nanpercentile(bs[:,i],97.5),2)))
for nm,r in [('v3_event_robust',rows),('v3_regression',rr),('v3_occupation_event_changes',orows)]:
    f=f'results/{nm}.csv'; d=pd.DataFrame(r)
    try: d=pd.concat([pd.read_csv(f).query('event!=@ev'),d])
    except FileNotFoundError: pass
    d.to_csv(f,index=False)
print(ev, pd.DataFrame(rows)[['exposure','estimator','n_firms','did_pp','ci_lo','ci_hi','pctile_random_skill_sets']].to_string())
print(pd.DataFrame(rr)[['exposure','term','coef','lo','hi']].to_string())
