"""O1-O3 re-checks with the added 2023-24 Naukri snapshots (Apr 2023, Jan 2024, Jun 2024). Writes results/v4_*.csv"""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np
from scipy import stats
from skills_dict_v1 import SK1
rng=np.random.default_rng(11)
L=['naukri_octdec20','naukri23','naukri23apr','naukri24jan','naukri24jun','naukri25']
M={p:pd.read_pickle(f'data/mat_{p}.pkl') for p in L}
S=M[L[0]]['skills']; si={s:i for i,s in enumerate(S)}
GR=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
def pool(ps,fam='short'):
    return np.vstack([M[p][fam] for p in ps]), np.concatenate([M[p]['occ'] for p in ps])
P23,O23=pool(['naukri23','naukri23apr']); P24,O24=pool(['naukri24jan','naukri24jun']); P25,O25=M['naukri25']['short'],M['naukri25']['occ']; P20,O20=M['naukri_octdec20']['short'],M['naukri_octdec20']['occ']
print('n',len(P20),len(P23),len(P24),len(P25))
# O1
def two(a,b):
    pa,pb=a.mean(0),b.mean(0); se=np.sqrt(pa*(1-pa)/len(a)+pb*(1-pb)/len(b)); return (pb-pa)*100,(pb-pa)/np.where(se==0,1,se)
# noise floor: Mar23 vs Apr23 (same season, different crawl)
dn,zn=two(M['naukri23']['short'],M['naukri23apr']['short'])
d1,z1=two(P23,P24); d2,z2=two(P24,P25); d3,z3=two(P23,P25)
R=pd.DataFrame({'skill':S,'mar23_vs_apr23_pp':dn.round(2),'y23_to_y24_pp':d1.round(2),'z_23_24':z1.round(1),'y24_to_sep25_pp':d2.round(2),'z_24_25':z2.round(1),'y23_to_sep25_pp':d3.round(2),'z_23_25':z3.round(1)})
share=pd.DataFrame({p:M[p]['short'].mean(0)*100 for p in ['naukri23','naukri23apr','naukri24jan','naukri24jun','naukri25']},index=S).round(2)
R=R.join(share,on='skill'); R.to_csv('results/v4_o1_2023_24.csv',index=False)
sig=(np.abs(z3)>2.99); same=np.sign(d1)==np.sign(d3)
print('O1: mean abs Mar-vs-Apr 2023 diff pp',np.abs(dn).mean().round(2),'| mean abs 23->24',np.abs(d1).mean().round(2),'| 23->25',np.abs(d3).mean().round(2))
print('O1: skills sig 23->25:',sig.sum(),'of 27; of those sign same on 23->24:',(same&sig).sum(),'; sign agreement all 27:',same.sum(),'corr',np.corrcoef(d1,d3)[0,1].round(2))
# monotone path: spearman of share with time across 5 snapshots
tt=[2023.2,2023.3,2024.04,2024.45,2025.7]
mono=[stats.spearmanr(tt,share.loc[s].values)[0] for s in S]
R2=pd.DataFrame({'skill':S,'spearman_time':np.round(mono,2)}); R2.to_csv('results/v4_o1_path_monotone.csv',index=False)
print('monotone |rho|>=0.9:',(np.abs(mono)>=0.9).sum())
print(R.sort_values('z_23_25').to_string())
# O2
def cos(a,b): return 1-np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))
rows=[]
for nm,(A,oa,B,ob) in {'2020->2023':(P20,O20,P23,O23),'2023->2024':(P23,O23,P24,O24),'2024->2025':(P24,O24,P25,O25),'2023->2025':(P23,O23,P25,O25)}.items():
    for g in GR:
        a=A[oa==g]; b=B[ob==g]
        bs=[cos(a[rng.integers(0,len(a),len(a))].mean(0),b[rng.integers(0,len(b),len(b))].mean(0)) for _ in range(200)]
        rows.append(dict(pair=nm,group=g,n0=len(a),n1=len(b),index=round(cos(a.mean(0),b.mean(0)),4),lo=round(np.percentile(bs,2.5),4),hi=round(np.percentile(bs,97.5),4)))
O=pd.DataFrame(rows); O.to_csv('results/v4_o2_change_index.csv',index=False)
pv=O.pivot(index='group',columns='pair',values='index'); print(pv.round(4))
print('rank stab 23-24 vs 24-25',stats.spearmanr(pv['2023->2024'],pv['2024->2025']))
print('rank stab 23-24 vs 23-25',stats.spearmanr(pv['2023->2024'],pv['2023->2025']))
print('rank stab 20-23 vs 23-25',stats.spearmanr(pv['2020->2023'],pv['2023->2025']))
ao=pd.read_csv('results/v2_aioe_by_group.csv').set_index('group').aioe_mean
for c in pv.columns: print('AIOE vs',c,stats.spearmanr(pv[c],ao.loc[pv.index]))
# O3 ChatGPT / 5G with tighter windows
TECH=[i for i,s in enumerate(S) if SK1[s][1] in('IT','data/AI')]
di={g:P20[O20==g][:,TECH].mean() for g in GR}; top=sorted(di,key=di.get,reverse=True)[:3]
al=sorted(GR,key=lambda g:ao[g],reverse=True)[:3]
EV={'ChatGPT Nov 2022':['generative AI/LLM','machine learning'],'5G Oct 2022':['5G/IoT/telecom tech','cybersecurity','cloud (aws/azure/gcp)']}
WIN={'2020->2023 (5-6 mo after)':(P20,O20,P23,O23),'2020->2024':(P20,O20,P24,O24),'2023->2024 (post-event drift)':(P23,O23,P24,O24),'2020->2025':(P20,O20,P25,O25)}
rows=[]
for wn,(A,oa,B,ob) in WIN.items():
  for en,ex in [('digital top3',top),('AIOE top3',al)]:
    ea=np.isin(oa,ex); eb=np.isin(ob,ex)
    f=lambda A,B,ea,eb:((B[eb].mean(0)-A[ea].mean(0))-(B[~eb].mean(0)-A[~ea].mean(0)))*100
    base=f(A,B,ea,eb)
    bs=[]
    for _ in range(150):
        xa=rng.integers(0,len(A),len(A)); xb=rng.integers(0,len(B),len(B)); bs.append(f(A[xa],B[xb],ea[xa],eb[xb]))
    bs=np.array(bs)
    for evn,sk in EV.items():
        idx=[si[s] for s in sk]; m=base[idx].mean(); b=bs[:,idx].mean(1)
        null=np.array([base[rng.choice(27,len(sk),replace=False)].mean() for _ in range(3000)])
        rows.append(dict(window=wn,exposed=en,event_skills=evn,mean_did_pp=round(m,2),lo=round(np.percentile(b,2.5),2),hi=round(np.percentile(b,97.5),2),pctile_vs_random=round((null<m).mean()*100),n_pre=len(A),n_post=len(B)))
R3=pd.DataFrame(rows); R3.to_csv('results/v4_o3_event_windows.csv',index=False); print(R3.to_string())
