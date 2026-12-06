"""Shock exposure by skill and occupation (equal-length text, Naukri 2015-17 vs Sept 2025). Descriptive, two time points."""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from prep import *; from skills_dict import SK
a=tag(load2016(trunc=350)); b=tag(load2025(tags=False)); b['txt']=b.txt.str.slice(0,410)
WC=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
a=a[a.occ.isin(WC)]; b=b[b.occ.isin(WC)]
M=lambda df: pd.DataFrame({k:df.txt.str.contains(rx,regex=True) for k,(rx,c) in SK.items()}).astype(float)
Ma,Mb=M(a),M(b)
A=Ma.groupby(a.occ.values).mean()*100; B=Mb.groupby(b.occ.values).mean()*100; Dl=(B-A).loc[WC]
Dl.round(2).to_csv('results/shock_matrix_occ_x_skill_pp.csv')
occ=pd.DataFrame({'shock_mean_abs_pp':Dl.abs().mean(axis=1),'n_skills_up_gt1pp':(Dl>1).sum(axis=1),'n_skills_down_lt-1pp':(Dl<-1).sum(axis=1)}).sort_values('shock_mean_abs_pp',ascending=False)
occ.round(2).to_csv('results/shock_by_occupation.csv'); print(occ.round(2))
ov=pd.read_csv('results/skill_change_overall_2016_2025_len350.csv').set_index('skill')
sk=pd.DataFrame({'share2016':ov.share2016,'share2025':ov.share2025,'abs_change_pp':ov.diff_pp.abs(),'ratio':(ov.share2025/ov.share2016.clip(lower=0.01)),'mean_abs_across_occ_pp':Dl.abs().mean(),'occ_up_gt0':(Dl>0).sum(),'z':ov.z})
sk['pattern']=np.where((sk.share2016<=1.0)&(sk.ratio>=2.9)&(sk.z>2.99),'emergence (radical-type)',np.where((sk.z.abs()>2.99),'gradual shift (incremental-type)','no robust change'))
sk=sk.sort_values('abs_change_pp',ascending=False); sk.round(2).to_csv('results/shock_by_skill.csv'); print(sk.round(2).to_string())
fig,ax=plt.subplots(figsize=(8,4.6)); order=Dl.abs().mean().sort_values(ascending=False).index; M2=Dl[order]
im=ax.imshow(M2.values,cmap='RdBu_r',vmin=-14,vmax=14,aspect='auto'); ax.set_xticks(range(len(order))); ax.set_xticklabels(order,rotation=60,ha='right',fontsize=7); ax.set_yticks(range(len(M2.index))); ax.set_yticklabels(M2.index,fontsize=8)
for i in range(M2.shape[0]):
    for j in range(M2.shape[1]):
        v=M2.values[i,j]
        if abs(v)>=3: ax.text(j,i,f'{v:.0f}',ha='center',va='center',fontsize=6)
plt.colorbar(im,label='Change in share of ads (pp)'); plt.savefig('figures/f9_shock_heatmap.png',dpi=200,bbox_inches='tight')
