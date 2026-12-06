"""Event DiD with cleaner windows from the added data: (a) ChatGPT/5G: Naukri May 2022 vs Naukri Mar 2023 and Apr 2023 (same site, same text format);
(b) COVID: Monster 2019 vs Monster 2021 (same site, long text). Benchmark = random skill sets. Writes results/v4_o3_new_windows.csv"""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np
from skills_dict_v1 import SK1
rng=np.random.default_rng(5)
M={p:pd.read_pickle(f'data/mat_{p}.pkl') for p in ['naukri22may','naukri23','naukri23apr','monster19','monster21']}
S=M['naukri22may']['skills']; si={s:i for i,s in enumerate(S)}
GR=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
TECH=[i for i,s in enumerate(S) if SK1[s][1] in('IT','data/AI')]
ao=pd.read_csv('results/v2_aioe_by_group.csv').set_index('group').aioe_mean
CH=['generative AI/LLM','machine learning']; G5=['5G/IoT/telecom tech','cybersecurity','cloud (aws/azure/gcp)']; CO=['remote/hybrid work','collaboration tools','cloud (aws/azure/gcp)','e-commerce','digital marketing/seo']
def run(p0,p1,fam,evs,label):
    A=M[p0][fam]; oa=M[p0]['occ']; B=M[p1][fam]; ob=M[p1]['occ']
    print(label,'n_pre',len(A),'n_post',len(B),'occ pre',pd.Series(oa).value_counts().to_dict())
    di={g:A[oa==g][:,TECH].mean() for g in GR if (oa==g).sum()>=100}; top=sorted(di,key=di.get,reverse=True)[:3]
    defs={'digital top3':top}
    if any(e[0].startswith('ChatGPT') for e in evs): defs['AIOE top3']=sorted([g for g in di],key=lambda g:ao[g],reverse=True)[:3]
    out=[]
    for dn,ex in defs.items():
        ea=np.isin(oa,ex); eb=np.isin(ob,ex)
        f=lambda A,B,ea,eb:((B[eb].mean(0)-A[ea].mean(0))-(B[~eb].mean(0)-A[~ea].mean(0)))*100
        base=f(A,B,ea,eb); bs=[]
        for _ in range(200):
            xa=rng.integers(0,len(A),len(A)); xb=rng.integers(0,len(B),len(B)); bs.append(f(A[xa],B[xb],ea[xa],eb[xb]))
        bs=np.array(bs)
        for en,sk in evs:
            idx=[si[s] for s in sk]; m=base[idx].mean(); b=bs[:,idx].mean(1)
            null=np.array([base[rng.choice(27,len(sk),replace=False)].mean() for _ in range(3000)])
            out.append(dict(window=label,exposed=dn,exposed_groups=', '.join(ex),event=en,mean_did_pp=round(m,2),lo=round(np.percentile(b,2.5),2),hi=round(np.percentile(b,97.5),2),pctile_vs_random=round((null<m).mean()*100),n_pre=len(A),n_post=len(B),n_exposed_pre=int(ea.sum())))
    return out
R=[]
R+=run('naukri22may','naukri23','short',[('ChatGPT Nov 2022',CH),('5G Oct 2022',G5)],'Naukri May 2022 -> Mar 2023')
R+=run('naukri22may','naukri23apr','short',[('ChatGPT Nov 2022',CH),('5G Oct 2022',G5)],'Naukri May 2022 -> Apr 2023')
R+=run('monster19','monster21','long',[('COVID Mar 2020',CO)],'Monster 2019 -> Monster Sep20-Aug21')
R=pd.DataFrame(R); R.to_csv('results/v4_o3_new_windows.csv',index=False); print(R.drop(columns=['exposed_groups']).to_string())
# placebo for same-source pair: Mar23 vs Apr23 (no event between)
R2=run('naukri23','naukri23apr','short',[('ChatGPT Nov 2022',CH),('5G Oct 2022',G5)],'PLACEBO Naukri Mar 2023 -> Apr 2023'); print(pd.DataFrame(R2).drop(columns=['exposed_groups']).to_string())
pd.DataFrame(R2).to_csv('results/v4_o3_placebo_mar_apr23.csv',index=False)
# O1 across 2022-23 same-format Naukri: May22 vs pooled 23
a=M['naukri22may']['short']; b=np.vstack([M['naukri23']['short'],M['naukri23apr']['short']])
pa,pb=a.mean(0),b.mean(0); se=np.sqrt(pa*(1-pa)/len(a)+pb*(1-pb)/len(b)); z=(pb-pa)/se
pd.DataFrame({'skill':S,'may22':pa*100,'y23':pb*100,'d_pp':(pb-pa)*100,'z':z}).round(2).to_csv('results/v4_o1_may22_to_2023.csv',index=False)
print(pd.DataFrame({'skill':S,'may22':pa*100,'y23':pb*100,'d':(pb-pa)*100,'z':z}).round(2).sort_values('d').to_string())
