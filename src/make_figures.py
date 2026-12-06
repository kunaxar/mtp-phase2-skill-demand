import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from prep import *
NAVY='#23373B'; OR='#EB811B'; TEAL='#377EB8'; GR='#9AA5A8'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans'})
# F1 framework
fig,ax=plt.subplots(figsize=(8,3.2)); ax.axis('off')
labels=['Public datasets\n(Table 5.1)','Harmonise and\nclean text','White-collar filter\n+ occupation map','Skill extraction\n(dictionary v0)','Skill shares by\noccupation, period','Change tests,\nevent windows','Diffusion fits\nand backtests']
status=['done (mirrors)','done','pilot v0','pilot v0','done','pilot','exploratory']
cols=[OR,OR,'#F5C48A','#F5C48A',OR,'#F5C48A','#F5C48A']
for i,(l,s,c) in enumerate(zip(labels,status,cols)):
    x=0.02+i*0.14; ax.add_patch(FancyBboxPatch((x,0.35),0.125,0.4,boxstyle='round,pad=0.01',fc=c,ec=NAVY,transform=ax.transAxes)); ax.text(x+0.0625,0.55,l,ha='center',va='center',fontsize=7,transform=ax.transAxes); ax.text(x+0.0625,0.25,s,ha='center',fontsize=7,color=NAVY,transform=ax.transAxes)
    if i<6: ax.annotate('',xy=(x+0.139,0.55),xytext=(x+0.126,0.55),arrowprops=dict(arrowstyle='->',color=NAVY),xycoords='axes fraction')
ax.text(0.02,0.92,'Dark orange: implemented in Phase 2. Light orange: pilot or exploratory, not final.',fontsize=8,transform=ax.transAxes)
plt.savefig('figures/f1_framework.png',dpi=200,bbox_inches='tight'); plt.close()
# F2 coverage
fig,ax=plt.subplots(figsize=(8,3.4))
rows=[('Naukri 22K (mirror)',2015.85,2017.03,OR),('Naukri India 2025 (mirror)',2025.73,2025.84,OR),('Naukri DS/SE 2024 (mirror)',2024.9,2024.98,OR),('LinkedIn 2023 (mirror, no India)',2023.6,2023.84,GR),('Stack Overflow survey 2018-25',2018,2025.9,OR),('LinkedIn 2023-24 (Kaggle)',2023.6,2024.5,'white'),('1.3M LinkedIn Jan 2024 (Kaggle)',2024.0,2024.08,'white'),('Naukri/Indeed 2020 (Kaggle)',2020.75,2021.0,'white')]
for i,(n,a,b,c) in enumerate(rows[::-1]): ax.barh(i,max(b-a,0.12),left=a,color=c,edgecolor=NAVY,hatch='//' if c=='white' else None)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows[::-1]],fontsize=8)
for n,d in [('Jio/UPI',2016.7),('GST',2017.5),('COVID',2020.2),('5G',2022.8),('ChatGPT',2022.92)]: ax.axvline(d,ls='--',color=NAVY,lw=0.7); ax.text(d,len(rows)-0.3,n,rotation=90,fontsize=7,va='bottom',ha='right')
ax.set_xlim(2014.5,2026.5); ax.set_xlabel('Year (bar widths widened for short windows). Hatched: not yet obtained (Kaggle).'); plt.savefig('figures/f2_coverage.png',dpi=200,bbox_inches='tight'); plt.close()
# F3 occupation shares
a=tag(load2016(trunc=350)); b=tag(load2025(tags=False))
sa=a.occ.value_counts(normalize=True)*100; sb=b.occ.value_counts(normalize=True)*100
order=['software/IT','operations/management','marketing/sales','HR/admin','finance/accounting','data/analytics','education/teaching','excluded/blue-collar or ambiguous','unmapped']
x=np.arange(len(order)); fig,ax=plt.subplots(figsize=(8,3.6)); ax.bar(x-0.2,[sa.get(o,0) for o in order],0.4,color=NAVY,label=f'Naukri 2015-17 (n={len(a):,})'); ax.bar(x+0.2,[sb.get(o,0) for o in order],0.4,color=OR,label=f'Naukri Sept 2025 (n={len(b):,})')
ax.set_xticks(x); ax.set_xticklabels([o.replace('excluded/blue-collar or ambiguous','excluded').replace('operations/management','operations/\nmanagement') for o in order],rotation=35,ha='right',fontsize=8); ax.set_ylabel('% of ads'); ax.legend(frameon=False); plt.savefig('figures/f3_occupation_shares.png',dpi=200,bbox_inches='tight'); plt.close()
pd.DataFrame({'share2016':sa,'share2025':sb}).round(2).to_csv('results/occupation_group_shares.csv')
# F4 skill change
d=pd.read_csv('results/skill_change_overall_2016_2025_len350.csv').sort_values('diff_pp')
fig,ax=plt.subplots(figsize=(8,5.6)); c=[OR if v>0 else NAVY for v in d.diff_pp]; ax.barh(d.skill,d.diff_pp,color=c,xerr=[d.diff_pp-d.ci_lo,d.ci_hi-d.diff_pp],ecolor=GR,capsize=2); ax.axvline(0,color='k',lw=0.6); ax.set_xlabel('Change in share of ads mentioning the skill, 2015-17 to Sept 2025 (percentage points, 95% CI)'); plt.savefig('figures/f4_skill_change.png',dpi=200,bbox_inches='tight'); plt.close()
# F5 occupation index
o=pd.read_csv('results/occupation_change_index_len350.csv').sort_values('change_index')
fig,ax=plt.subplots(figsize=(8,3.4)); ax.barh(o.occupation,o.change_index,color=OR,xerr=[o.change_index-o.lo,o.hi-o.change_index],ecolor=NAVY,capsize=3); ax.set_xlabel('Skill-profile change index (cosine distance, 0 = same profile), bootstrap 95% CI'); plt.savefig('figures/f5_occupation_index.png',dpi=200,bbox_inches='tight'); plt.close()
# F6 placebo
p=pd.read_csv('results/placebo_splits_2016.csv'); fig,ax=plt.subplots(figsize=(8,3.2)); cl=[OR if 'Jio' in s else NAVY for s in p.split]; ax.bar(p.split.str.replace('placebo ','p '),p.n_sig_bonf,color=cl); 
for i,(v,m) in enumerate(zip(p.n_sig_bonf,p.max_abs_z)): ax.text(i,v+0.2,f'max |z|={m}',ha='center',fontsize=8)
ax.set_ylabel('Skills (of 23) significant after\nBonferroni correction'); ax.set_xlabel('Split date inside the 2015-17 Naukri sample (orange = Jio 4G launch)'); plt.xticks(rotation=20); plt.savefig('figures/f6_placebo.png',dpi=200,bbox_inches='tight'); plt.close()
# F7 SO
s=pd.read_csv('results/so_india_tech_use.csv'); fig,ax=plt.subplots(figsize=(8,3.6))
for col,c in [('Python_pct',NAVY),('AWS_pct',OR),('Azure_pct',TEAL),('Docker_pct','#4DAF4A'),('AI_use_pct','#984EA3')]: ax.plot(s.year,s[col],marker='o',label=col.replace('_pct','').replace('AI_use','AI tools'),color=c)
ax.axvline(2021,ls=':',color=GR); ax.text(2021.05,3,'question redesign',fontsize=7,color=GR); ax.set_ylabel('% of India respondents'); ax.legend(frameon=False,ncol=5,fontsize=8,loc='upper left'); plt.savefig('figures/f7_so_series.png',dpi=200,bbox_inches='tight'); plt.close()
# F8 backtest
g=pd.read_csv('results/diffusion_backtest.csv'); x=np.arange(len(g)); fig,ax=plt.subplots(figsize=(8,3.2)); w=0.27
for i,(col,lab,c) in enumerate([('mae_logistic_pp','Logistic',OR),('mae_last_value_pp','Last value',NAVY),('mae_linear_pp','Linear trend',GR)]): ax.bar(x+(i-1)*w,g[col],w,label=lab,color=c)
ax.set_xticks(x); ax.set_xticklabels(g.series); ax.set_ylabel('1-step backtest MAE (pp)'); ax.legend(frameon=False); plt.savefig('figures/f8_backtest.png',dpi=200,bbox_inches='tight'); plt.close()
print('ok')
