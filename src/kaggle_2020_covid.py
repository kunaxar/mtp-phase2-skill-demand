"""Real Kaggle data: Naukri Feb-Jun 2020 (PromptCloud), Indeed India Nov-Dec 2020. COVID event window + three-period skill path.
Run from repo root; expects KG dir with the downloaded files (see README)."""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, math, json, sys
from prep import clean, tag, load2016, load2025
from skills_dict import SK
KG='/downloads/kg/'
WC=['software/IT','data/analytics','finance/accounting','marketing/sales','HR/admin','operations/management','education/teaching']
KEYS=['uniq_id','job_title','post_date','job_description','country']
def rd(f):
    rows=[]
    for l in open(f):
        l=l.strip(); i=0; dec=json.JSONDecoder()
        while i<len(l):
            try: r,j=dec.raw_decode(l,i)
            except Exception: break
            rows.append({k:r.get(k) for k in KEYS}); i=j
            while i<len(l) and l[i] in ' \t\r': i+=1
    return pd.DataFrame(rows)
def prep(df,date,desc,src,trunc=350):
    df=df.drop_duplicates('uniq_id').copy(); df['t']=pd.to_datetime(df[date],errors='coerce'); df=df.dropna(subset=['t'])
    df['title']=df.job_title; df['txt']=(df.job_title.fillna('').map(clean)+' '+df[desc].fillna('').map(clean).str.slice(0,trunc)); return tag(df[['title','txt','t','occ' if 'occ' in df else 'title']].assign(src=src)) if False else tag(df[['title','txt','t']].assign(src=src))
nk=rd(KG+'naukri-job-listing-dataset-2020/marketing_sample_for_naukri_com-naukri_job_data__20200201_20200630__30k_data.ldjson')
ni=rd(KG+'indeed-india-job-dataset/marketing_sample_for_indeed_co_in-indeed_co_in_job__20201101_20201231__5k_data.ldjson')
prof=[dict(file='Naukri 2020 (PromptCloud)',raw=len(nk),unique=nk.uniq_id.nunique(),country_India=int((nk.country=='India').sum()),date_min=str(pd.to_datetime(nk.post_date,errors='coerce').min().date()),date_max=str(pd.to_datetime(nk.post_date,errors='coerce').max().date())),
      dict(file='Indeed India Nov-Dec 2020 (PromptCloud)',raw=len(ni),unique=ni.uniq_id.nunique(),country_India=int((ni.country=='IN').sum()),date_min=str(pd.to_datetime(ni.post_date,errors='coerce').min().date()),date_max=str(pd.to_datetime(ni.post_date,errors='coerce').max().date()))]
N20=prep(nk,'post_date','job_description','naukri2020'); I20=prep(ni,'post_date','job_description','indeed2020')
for p,d in zip(prof,[N20,I20]): p['white_collar_mapped']=int(d.occ.isin(WC).sum()); p['median_desc_chars']=int(d.txt.str.len().median())
pd.DataFrame(prof).to_csv('results/kaggle2020_profile.csv',index=False); print(pd.DataFrame(prof).to_string(index=False))
A=tag(load2016(trunc=350)); B=tag(load2025(tags=False)); B['txt']=B.txt.str.slice(0,410)
def sh(df): 
    df=df[df.occ.isin(WC)]; return pd.DataFrame({k:df.txt.str.contains(rx,regex=True) for k,(rx,c) in SK.items()}).astype(float)
S={n:sh(d) for n,d in [('naukri2015_17',A),('naukri2020',N20),('indeed2020',I20),('naukri2025',B)]}
path=pd.DataFrame({n:100*s.mean() for n,s in S.items()}); path['chg_2015_17_to_2020']=path.naukri2020-path.naukri2015_17; path['chg_2020_to_2025']=path.naukri2025-path.naukri2020
path.round(2).to_csv('results/skill_path_three_periods.csv'); print(path.round(2).to_string())
print('n',{n:len(s) for n,s in S.items()})
# COVID window within Naukri 2020
d=N20[N20.occ.isin(WC)].copy(); M=pd.DataFrame({k:d.txt.str.contains(rx,regex=True) for k,(rx,c) in SK.items()}).astype(float); M.index=d.index
print(d.t.dt.to_period('M').value_counts().sort_index())
def test(cut,gap=14):
    c=pd.Timestamp(cut); pre=d.t<c-pd.Timedelta(days=gap); post=d.t>=c+pd.Timedelta(days=gap); n1,n2=int(pre.sum()),int(post.sum()); z={}; df={}
    if min(n1,n2)<500: return None
    for k in SK:
        x1,x2=M.loc[pre,k].sum(),M.loc[post,k].sum(); p=(x1+x2)/(n1+n2); se=math.sqrt(p*(1-p)*(1/n1+1/n2)); z[k]=((x2/n2-x1/n1)/se if se else 0); df[k]=100*(x2/n2-x1/n1)
    return n1,n2,pd.Series(z),pd.Series(df)
rows=[];ev=None
for name,cut in [('placebo 2020-02-20','2020-02-20'),('COVID 2020-03-24 (lockdown)','2020-03-24'),('placebo 2020-04-25','2020-04-25'),('placebo 2020-05-15','2020-05-15')]:
    r=test(cut)
    if r is None: rows.append(dict(split=name,note='too few ads')); continue
    n1,n2,z,df=r; rows.append(dict(split=name,n_pre=n1,n_post=n2,n_sig_bonf=int((z.abs()>2.99).sum()),max_abs_z=round(z.abs().max(),1),top_up=z.idxmax(),top_down=z.idxmin()))
    if 'COVID' in name: ev=pd.DataFrame({'pre_pct':100*M.loc[d.t<pd.Timestamp(cut)-pd.Timedelta(days=14)].mean(),'post_pct':100*M.loc[d.t>=pd.Timestamp(cut)+pd.Timedelta(days=14)].mean(),'diff_pp':df,'z':z}).round(2)
pd.DataFrame(rows).to_csv('results/covid_window_naukri2020.csv',index=False); print(pd.DataFrame(rows).to_string(index=False))
if ev is not None: ev.to_csv('results/covid_window_skills.csv'); print(ev.sort_values('z').to_string())
