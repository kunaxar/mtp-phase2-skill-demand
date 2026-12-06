"""Build one compact panel of Indian vacancy ads from all usable sources (real files, see README for Kaggle refs).
Columns: src, t (post date), title, d350 (first 350 chars of cleaned description), tags (skill tags if the source has them).
Run from repo root. Writes data/panel.pkl."""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, json, glob, re, html
from prep import clean, BOIL
KH='/home/sandbox/.cache/kagglehub/datasets/'
KG='/downloads/kg/'
KEYS=['company_name','uniq_id','job_title','post_date','job_description','country','crawl_timestamp']
def rd(f):
    rows=[]
    for l in open(f,errors='ignore'):
        l=l.strip(); i=0; dec=json.JSONDecoder()
        while i<len(l):
            try: r,j=dec.raw_decode(l,i)
            except Exception: break
            rows.append({k:r.get(k) for k in KEYS}); i=j
            while i<len(l) and l[i] in ' \t\r': i+=1
    return pd.DataFrame(rows)
def pc(src,f,india=('India','IN','india')):
    d=rd(f); n0=len(d); d=d.drop_duplicates('uniq_id')
    d=d[d.country.isin(india)|d.country.isna()]
    d['t']=pd.to_datetime(d.post_date,errors='coerce'); d=d.dropna(subset=['t'])
    d['title']=d.job_title.fillna('').map(clean); d['d350']=d.job_description.fillna('').map(clean).str.slice(0,350); d['tags']=''
    print(src,n0,len(d),d.t.min().date(),d.t.max().date(),flush=True)
    d['firm']=d.company_name.fillna('').astype(str).str.lower().str.strip(); d['dept']=''
    return d[['t','title','d350','tags','firm','dept']].assign(src=src)
P=[]
n=pd.read_csv('data/naukri22k.csv',low_memory=False).drop_duplicates('uniq_id')
n['t']=pd.to_datetime(n.postdate,errors='coerce',utc=True).dt.tz_localize(None); n=n.dropna(subset=['t'])
desc=n.jobdescription.fillna('').map(clean).map(lambda x: re.sub(BOIL,'',x)).str.slice(0,350)
P.append(pd.DataFrame({'t':n.t,'title':n.jobtitle.fillna('').map(clean),'d350':desc,'tags':n.skills.fillna('').map(clean),'firm':n.company.fillna('').astype(str).str.lower().str.strip(),'dept':'','src':'naukri2015_17'}))
P.append(pc('monster2019',glob.glob(KH+'promptcloud/jobs-on-monster-india/versions/1/home/sdf/*.ldjson')[0]))
P.append(pc('naukri2020_JanMar',glob.glob(KH+'promptcloud/naukri-job-listings-2020/versions/1/home/sdf/*.ldjson')[0]))
P.append(pc('naukri2020_FebJun',glob.glob(KG+'naukri-job-listings-2020/*.ldjson')[0] if glob.glob(KG+'naukri-job-listings-2020/*.ldjson') else glob.glob(KG+'naukri-job-listing-dataset-2020/*.ldjson')[0]))
P.append(pc('naukri2020_OctDec',glob.glob(KH+'promptcloud/naukri-job-listing-dataset/versions/1/*.ldjson')[0]))
P.append(pc('indeed2020_NovDec',glob.glob(KG+'indeed-india-job-dataset/*.ldjson')[0]))
P.append(pc('indeed2021_AprJun',glob.glob(KG+'indeed-india-job-listing-data/*.ldjson')[0]))
P.append(pc('indeed2021_JulSep',glob.glob(KH+'promptcloud/job-dataset-indeed-india/versions/1/*.ldjson')[0]))
P.append(pc('naukri2023_Dec',glob.glob(KH+'promptcloud/naukri-jobs-data-dec-2023/versions/1/*.ldjson')[0]))
m=pd.read_csv(glob.glob(KH+'riteshmn/naukri-jobs-data-mar-2023/versions/1/*.csv')[0]).drop_duplicates()
sk=m[[f'skill_{i}' for i in range(1,9)]].fillna('').agg(' '.join,axis=1).map(clean)
P.append(pd.DataFrame({'t':pd.Timestamp('2023-03-15'),'title':m.title.fillna('').map(clean),'d350':m['job-description'].fillna('').map(clean).str.slice(0,350),'tags':sk,'firm':m.company.fillna('').astype(str).str.lower().str.strip(),'dept':m.Dept.fillna('').astype(str).str.lower(),'src':'naukri2023_Mar'}))
l=pd.read_csv(glob.glob(KH+'michellemiranda/linkedin-jobs-dataset-for-india/versions/1/*.csv')[0]).drop_duplicates('id')
P.append(pd.DataFrame({'t':pd.to_datetime(l.publishedAt,errors='coerce'),'title':l.title.fillna('').map(clean),'d350':l.description.fillna('').map(clean).str.slice(0,350),'tags':'','firm':l.companyName.fillna('').astype(str).str.lower().str.strip(),'dept':'','src':'linkedin2023_24'}))
d=pd.read_pickle('data/in2025.pkl').drop_duplicates('jobId')
P.append(pd.DataFrame({'t':pd.Timestamp('2025-09-27'),'title':d.title.fillna('').map(clean),'d350':d.jobDescription.fillna('').map(clean).str.slice(0,350),'tags':d.tagsAndSkills.fillna('').map(clean),'firm':d.companyName.fillna('').astype(str).str.lower().str.strip(),'dept':'','src':'naukri2025'}))
A=pd.concat(P,ignore_index=True); A=A.dropna(subset=['t'])
A.to_pickle('data/panel.pkl'); print(A.groupby('src').agg(n=('t','size'),tmin=('t','min'),tmax=('t','max'),dlen=('d350',lambda s:int(s.str.len().median()))).to_string())
