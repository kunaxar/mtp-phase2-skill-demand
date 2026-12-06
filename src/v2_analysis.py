"""v2 analysis: O1 skill path, O3 event DiD with benchmark, O2 change index + stability + AIOE, O4/O5 add-ons. Outputs results/v2_*.csv"""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np
from scipy import stats
from skills_dict_v1 import SK1
rng=np.random.default_rng(7)
P=['naukri15_17','monster19','naukri_pre20','naukri_octdec20','indeed20','indeed21','naukri23','linkedin23','naukri25']
T={'naukri15_17':2016.0,'monster19':2019.3,'naukri_pre20':2020.0,'naukri_octdec20':2020.8,'indeed20':2020.8,'indeed21':2021.5,'naukri23':2023.2,'linkedin23':2023.6,'naukri25':2025.7}
M={p:pd.read_pickle(f'data/mat_{p}.pkl') for p in P}
S=M[P[0]]['skills']; GR=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
def sh(p,fam): return M[p][fam].mean(0)*100
# A: skill path
rows=[]
for p in P:
    for fam in ['long','short']:
        r=dict(period=p,family=fam,n_ads=len(M[p]['occ']),n_wc_before_cap=M[p]['n_wc_total'])
        r.update({s:round(v,2) for s,v in zip(S,sh(p,fam))}); rows.append(r)
pd.DataFrame(rows).to_csv('results/v2_skill_path.csv',index=False)
def diff(p0,p1,fam,occ=None,boot=0):
    a=M[p0][fam]; b=M[p1][fam]
    if occ is not None: a=a[M[p0]['occ']==occ]; b=b[M[p1]['occ']==occ]
    return a,b
def two(a,b):
    pa,pb=a.mean(0),b.mean(0); se=np.sqrt(pa*(1-pa)/len(a)+pb*(1-pb)/len(b)); return (pb-pa)*100,(pb-pa)/np.where(se==0,1,se)
# pairs
PAIRS=[('naukri15_17','naukri_pre20','long','GST Jul 2017 (Naukri 2015-17 vs Naukri Dec19-Mar20)'),
('naukri_pre20','naukri_octdec20','long','COVID Mar 2020 (Naukri pre vs Naukri Oct-Dec 2020)'),
('indeed20','indeed21','long','COVID extra (Indeed Nov-Dec 2020 vs Apr-Sep 2021)'),
('naukri_octdec20','naukri23','short','5G Oct 2022 + ChatGPT Nov 2022 (Naukri Oct-Dec 2020 vs Mar 2023)'),
('naukri23','naukri25','short','after ChatGPT (Naukri Mar 2023 vs Sep 2025)'),
('naukri_octdec20','naukri25','short','2020 vs 2025 total (short text)')]
rows=[]
for p0,p1,fam,lab in PAIRS:
    d,z=two(M[p0][fam],M[p1][fam]); 
    for s,x,zz in zip(S,d,z): rows.append(dict(pair=lab,family=fam,skill=s,d_pp=round(x,2),z=round(zz,1),robust=abs(zz)>2.99))
pd.DataFrame(rows).to_csv('results/v2_pair_changes.csv',index=False)
# AIOE by group
x=pd.read_excel('data/AIOE_DataAppendix.xlsx',sheet_name='Appendix A'); x['t']=x['Occupation Title'].str.lower()
KW={'software/IT':'software|computer program|computer systems|web developer|database|network|information security','data/analytics':'data scien|statistic|mathemat|operations research|database','finance/accounting':'account|financial|auditor|budget|loan|tax','marketing/sales':'marketing|sales|advertising|public relations|market research','HR/admin':'human resources|personnel|recruit|secretar|administrative','operations/management':'general and operations manager|project management|management analyst|logistic|industrial production manager','education/teaching':'teacher|postsecondary|instructor|tutor'}
aioe={g:x[x.t.str.contains(rx)].AIOE.mean() for g,rx in KW.items()}
pd.DataFrame({'group':list(aioe),'aioe_mean':[round(v,3) for v in aioe.values()],'n_matched_soc':[int(x.t.str.contains(KW[g]).sum()) for g in aioe]}).to_csv('results/v2_aioe_by_group.csv',index=False)
# O3 DiD
TECH=[i for i,s in enumerate(S) if SK1[s][1] in('IT','data/AI')]
def digital_intensity(p,fam):
    m=M[p][fam]; o=M[p]['occ']; return {g:m[o==g][:,TECH].mean()*100 for g in GR}
EV={'GST Jul 2017':(['tally/gst','sap/erp','payments/upi/fintech'],'naukri15_17','naukri_pre20','long'),
'COVID Mar 2020 (Naukri)':(['remote/hybrid work','collaboration tools','cloud (aws/azure/gcp)','e-commerce','digital marketing/seo'],'naukri_pre20','naukri_octdec20','long'),
'COVID Mar 2020 (Indeed)':(['remote/hybrid work','collaboration tools','cloud (aws/azure/gcp)','e-commerce','digital marketing/seo'],'indeed20','indeed21','long'),
'5G Oct 2022':(['5G/IoT/telecom tech','cybersecurity','cloud (aws/azure/gcp)'],'naukri_octdec20','naukri23','short'),
'ChatGPT Nov 2022':(['generative AI/LLM','machine learning'],'naukri_octdec20','naukri23','short'),
'ChatGPT (to Sep 2025)':(['generative AI/LLM','machine learning'],'naukri_octdec20','naukri25','short')}
si={s:i for i,s in enumerate(S)}
def did_all(p0,p1,fam,exposed,idx,B=0):
    a=M[p0][fam]; b=M[p1][fam]; oa=M[p0]['occ']; ob=M[p1]['occ']
    ea=np.isin(oa,exposed); eb=np.isin(ob,exposed)
    def f(ia,ib):
        return ((b[ib&eb][:,idx].mean(0)-a[ia&ea][:,idx].mean(0))-(b[ib&~eb][:,idx].mean(0)-a[ia&~ea][:,idx].mean(0)))*100
    return f,ea,eb
rows=[];allrows=[]
for ev,(sk,p0,p1,fam) in EV.items():
    di=digital_intensity(p0,fam); top=sorted(di,key=di.get,reverse=True)
    defs={'digital-intensity top3':top[:3]}
    if ev.startswith('ChatGPT'):
        al=sorted(GR,key=lambda g:aioe[g],reverse=True); defs['AIOE top3']=al[:3]
    for dn,exposed in defs.items():
        f,ea,eb=did_all(p0,p1,fam,exposed,list(range(len(S))))
        ia=np.ones(ea.size,bool); ib=np.ones(eb.size,bool)
        base=f(ia,ib); 
        bs=[]
        for _ in range(200):
            xa=rng.integers(0,ea.size,ea.size); xb=rng.integers(0,eb.size,eb.size)
            a=M[p0][fam][xa]; b=M[p1][fam][xb]; ea2=ea[xa]; eb2=eb[xb]
            bs.append(((b[eb2].mean(0)-a[ea2].mean(0))-(b[~eb2].mean(0)-a[~ea2].mean(0)))*100)
        bs=np.array(bs); lo,hi=np.percentile(bs,[2.5,97.5],axis=0)
        for s in S:
            allrows.append(dict(event=ev,exposure=dn,skill=s,did_pp=round(base[si[s]],2),lo=round(lo[si[s]],2),hi=round(hi[si[s]],2)))
        ev_idx=[si[s] for s in sk]
        mean_ev=base[ev_idx].mean(); 
        # benchmark: random same-size sets of skills
        null=[base[rng.choice(len(S),len(sk),replace=False)].mean() for _ in range(5000)]
        pct=(np.mean(np.array(null)<mean_ev))*100
        rows.append(dict(event=ev,pre=p0,post=p1,family=fam,exposure=dn,exposed=', '.join(exposed),event_skills=', '.join(sk),mean_did_pp=round(mean_ev,2),
          ci_lo=round(bs[:,ev_idx].mean(1).tolist() and np.percentile(bs[:,ev_idx].mean(1),2.5),2),ci_hi=round(np.percentile(bs[:,ev_idx].mean(1),97.5),2),
          pctile_vs_random_skill_sets=round(pct,0),n_pre=ea.size,n_post=eb.size,
          all27_mean_abs_did=round(np.abs(base).mean(),2)))
pd.DataFrame(allrows).to_csv('results/v2_did_by_skill.csv',index=False)
R=pd.DataFrame(rows); R.to_csv('results/v2_event_did.csv',index=False); print(R.drop(columns=['exposed','event_skills']).to_string())
# placebo: random halves of the pre period (no event) -> distribution of event-skill mean DiD
rows=[]
for ev,(sk,p0,p1,fam) in EV.items():
    di=digital_intensity(p0,fam); top=sorted(di,key=di.get,reverse=True)[:3]
    a=M[p0][fam]; oa=M[p0]['occ']; e=np.isin(oa,top); idx=[si[s] for s in sk]; v=[]
    for _ in range(300):
        h=rng.random(a.shape[0])<0.5
        v.append(((a[~h&e][:,idx].mean(0)-a[h&e][:,idx].mean(0))-(a[~h&~e][:,idx].mean(0)-a[h&~e][:,idx].mean(0))).mean()*100)
    rows.append(dict(event=ev,placebo_sd_pp=round(np.std(v),3),placebo_p95_abs_pp=round(np.percentile(np.abs(v),95),3)))
pd.DataFrame(rows).to_csv('results/v2_placebo_within_pre.csv',index=False); print(pd.DataFrame(rows))
# O2 change index
def cos(a,b): return 1-np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))
OP=[('naukri15_17','naukri_pre20','long'),('naukri_pre20','naukri_octdec20','long'),('naukri_octdec20','naukri23','short'),('naukri23','naukri25','short'),('naukri_octdec20','naukri25','short')]
rows=[]
for p0,p1,fam in OP:
    for g in GR:
        a=M[p0][fam][M[p0]['occ']==g]; b=M[p1][fam][M[p1]['occ']==g]
        if len(a)<100 or len(b)<100: continue
        d=cos(a.mean(0),b.mean(0)); bs=[]
        for _ in range(200):
            x=a[rng.integers(0,len(a),len(a))].mean(0); y=b[rng.integers(0,len(b),len(b))].mean(0); bs.append(cos(x,y))
        rows.append(dict(pair=f'{p0}->{p1}',family=fam,group=g,n0=len(a),n1=len(b),index=round(d,4),lo=round(np.percentile(bs,2.5),4),hi=round(np.percentile(bs,97.5),4)))
O=pd.DataFrame(rows); O.to_csv('results/v2_occupation_change_index.csv',index=False)
pv=O.pivot(index='group',columns='pair',values='index'); print(pv.round(4)); 
rk=[]
cols=list(pv.columns)
for i in range(len(cols)):
    for j in range(i+1,len(cols)):
        sub=pv[[cols[i],cols[j]]].dropna(); 
        if len(sub)>=5: r,pp=stats.spearmanr(sub.iloc[:,0],sub.iloc[:,1]); rk.append(dict(pair_a=cols[i],pair_b=cols[j],n=len(sub),spearman=round(r,2),p=round(pp,3)))
pd.DataFrame(rk).to_csv('results/v2_rank_stability.csv',index=False); print(pd.DataFrame(rk))
last=pv[cols[-1]].dropna(); aa=pd.Series(aioe).loc[last.index]; r,pp=stats.spearmanr(last,aa)
pd.DataFrame([dict(index_pair=cols[-1],n_groups=len(last),spearman_with_aioe=round(r,2),p=round(pp,3))]).to_csv('results/v2_o2_vs_aioe.csv',index=False); print('AIOE',r,pp)
# O4 logistic scenario
LONG=['naukri15_17','monster19','naukri_pre20','naukri_octdec20','indeed21','linkedin23','naukri25']
t=np.array([T[p] for p in LONG]); rows=[]
for s in ['cloud (aws/azure/gcp)','devops/docker/k8s','python','machine learning','generative AI/LLM','remote/hybrid work']:
    y=np.array([sh(p,'long')[si[s]] for p in LONG])/100
    for scen,mult in [('low',1.5),('base',2.0),('high',3.0)]:
        K=min(0.95,max(y.max()*mult,0.05)); yy=np.clip(y,0.0005,K-0.0005); z=np.log(yy/(K-yy))
        b,a=np.polyfit(t,z,1); 
        pr=lambda yr:K/(1+np.exp(-(a+b*yr)))*100
        rows.append(dict(skill=s,scenario=scen,ceiling_pct=round(K*100,1),slope_logit_per_yr=round(b,2),fit_2025=round(pr(2025.7),2),obs_2025=round(y[-1]*100,2),proj_2026=round(pr(2026.7),2),proj_2027=round(pr(2027.7),2),proj_2028=round(pr(2028.7),2)))
pd.DataFrame(rows).to_csv('results/v2_o4_scenarios.csv',index=False); print(pd.DataFrame(rows).to_string())
# O5 sensitivity
a=M['naukri15_17']['long']; b=M['naukri25']['long']
d,z=two(a,b); s0=a.mean(0)*100; s1=b.mean(0)*100; rows=[]
for base in [1,2]:
    for ratio in [2,3,5]:
        em=[S[i] for i in range(len(S)) if s0[i]<=base and s1[i]/max(s0[i],0.01)>=ratio and z[i]>2.99]
        rows.append(dict(max_base_share_pct=base,min_ratio=ratio,n_emergent=len(em),skills=', '.join(em)))
pd.DataFrame(rows).to_csv('results/v2_o5_emergence_sensitivity.csv',index=False); print(pd.DataFrame(rows).to_string())
rows=[]
for g in GR:
    a=M['naukri15_17']['long'][M['naukri15_17']['occ']==g]; b=M['naukri25']['long'][M['naukri25']['occ']==g]
    d,z=two(a,b); rows.append(dict(group=g,n_skills_up_sig=int(((z>2.99)).sum()),n_skills_down_sig=int((z<-2.99).sum()),n_no_change=int((abs(z)<=2.99).sum()),top_up=', '.join(S[i] for i in np.argsort(-d)[:3]),top_down=', '.join(S[i] for i in np.argsort(d)[:2])))
pd.DataFrame(rows).to_csv('results/v2_o5_affected_vs_not.csv',index=False); print(pd.DataFrame(rows).to_string())
