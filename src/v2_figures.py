import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sp=pd.read_csv('results/v2_skill_path.csv'); L=sp[sp.family=='long'].set_index('period')
order=['naukri15_17','monster19','naukri_pre20','naukri_octdec20','indeed21','linkedin23','naukri25']
lab=['Naukri\n2015-17','Monster\n2019','Naukri\nDec19-Mar20','Naukri\nOct-Dec20','Indeed\n2021','LinkedIn\n2023-24','Naukri\nSep 2025']
fig,ax=plt.subplots(1,2,figsize=(11,4.2))
for s in ['cloud (aws/azure/gcp)','python','devops/docker/k8s','sap/erp','machine learning','generative AI/LLM','remote/hybrid work']:
    ax[0].plot(range(len(order)),L.loc[order,s].values,marker='o',label=s)
ax[0].set_xticks(range(len(order))); ax[0].set_xticklabels(lab,fontsize=6.5); ax[0].set_ylabel('% of white-collar ads'); ax[0].legend(fontsize=6); ax[0].set_title('Rising skills (equal-length text)',fontsize=9)
for s in ['java','sql','mobile app dev','e-commerce','javascript/react','digital marketing/seo']:
    ax[1].plot(range(len(order)),L.loc[order,s].values,marker='o',label=s)
ax[1].set_xticks(range(len(order))); ax[1].set_xticklabels(lab,fontsize=6.5); ax[1].legend(fontsize=6); ax[1].set_title('Falling or mixed skills',fontsize=9)
plt.tight_layout(); plt.savefig('figures/f10_skill_path.png',dpi=200)
E=pd.read_csv('results/v2_event_did.csv'); E=E[E.exposure=='digital-intensity top3'].reset_index(drop=True)
fig,ax=plt.subplots(figsize=(7.5,3.4)); y=np.arange(len(E))
ax.errorbar(E.mean_did_pp,y,xerr=[E.mean_did_pp-E.ci_lo,E.ci_hi-E.mean_did_pp],fmt='o',capsize=3)
ax.axvline(0,color='k',lw=.7); ax.set_yticks(y); ax.set_yticklabels(E.event,fontsize=7.5); ax.set_xlabel('Exposed minus less-exposed change in event-skill share (pp), 95% bootstrap CI'); ax.invert_yaxis()
plt.tight_layout(); plt.savefig('figures/f11_event_did.png',dpi=200)
O=pd.read_csv('results/v2_occupation_change_index.csv'); O=O[O.family=='long']; pr=O.pair.unique()
fig,ax=plt.subplots(figsize=(8,3.8)); gs=sorted(O.group.unique()); w=0.8/len(pr)
for i,p in enumerate(pr):
    q=O[O.pair==p].set_index('group').reindex(gs); ax.bar(np.arange(len(gs))+i*w,q['index'],w,yerr=[(q['index']-q.lo).fillna(0),(q.hi-q['index']).fillna(0)],label=p.replace('naukri_',' ').replace('->',' to '),capsize=1.5)
ax.set_xticks(np.arange(len(gs))+0.4); ax.set_xticklabels(gs,rotation=25,ha='right',fontsize=7); ax.set_ylabel('Change index (cosine distance)'); ax.legend(fontsize=5.5)
plt.tight_layout(); plt.savefig('figures/f12_occ_index_periods.png',dpi=200)
