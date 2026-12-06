"""Add free public Naukri snapshots (Kaggle, riteshmn): Apr 2023, Jan 2024, Jun 2024. Writes data/panel_new.pkl"""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, glob
from prep import clean
KH='/home/sandbox/.cache/kagglehub/datasets/riteshmn/'
P=[]
a=pd.read_csv(KH+'naukri-jobs-data-april-2023/versions/1/April 2023.csv',low_memory=False,encoding='latin1')
a=a[a.title.notna()]
a['k']=a['title href']
a=a.drop_duplicates('k')
sk=a[['fleft','fleft 2','fleft 3','fleft 4','fleft 5','fleft 6','fleft 7','fleft 8']].fillna('').agg(' '.join,axis=1).map(clean)
P.append(pd.DataFrame({'t':pd.Timestamp('2023-04-15'),'title':a.title.map(clean),'d350':a['ellipsis 4'].fillna('').map(clean).str.slice(0,350),'tags':sk,'firm':a.subTitle.fillna('').astype(str).str.lower().str.strip(),'dept':a.dept.fillna('').astype(str).str.lower(),'src':'naukri2023_Apr'}))
for ver,tag,dt in [('naukri-jan-2024-jobs-data/versions/2','naukri2024_Jan','2024-01-15'),('naukri-june-2024-jobs-data/versions/1','naukri2024_Jun','2024-06-15')]:
    L=[]
    for f in glob.glob(KH+ver+'/*.csv'):
        j=pd.read_csv(f,low_memory=False,encoding='latin1'); j['dept']=f.split('/')[-1][:-4].replace(' _ ',' & '); L.append(j)
    j=pd.concat(L); j=j[j.title.notna()].drop_duplicates('title href')
    sk=j[[c for c in j.columns if c.startswith('dot-gt')]].fillna('').agg(' '.join,axis=1).map(clean)
    P.append(pd.DataFrame({'t':pd.Timestamp(dt),'title':j.title.map(clean),'d350':j['job-desc'].fillna('').map(clean).str.slice(0,350),'tags':sk,'firm':j['comp-name'].fillna('').astype(str).str.lower().str.strip(),'dept':j.dept.str.lower(),'src':tag}))
A=pd.concat(P,ignore_index=True); A.to_pickle('data/panel_new.pkl')
print(A.groupby('src').agg(n=('t','size'),firms=('firm','nunique'),dlen=('d350',lambda s:int(s.str.len().median()))).to_string())

# --- second batch: Naukri May 2022 (kuchhbhi) and Monster India Jul-Aug 2021 (crawlfeeds)
import json
K='/home/sandbox/.cache/kagglehub/datasets/'
k=pd.read_csv(K+'kuchhbhi/latest-30k-jobs-data/versions/1/Naukri Jobs Data.csv')
k=k.drop_duplicates(['job_post','company','job_description','job_location'])
n22=pd.DataFrame({'t':pd.Timestamp('2022-05-22'),'title':k.job_post.fillna('').map(clean),'d350':k.job_description.fillna('').map(clean).str.slice(0,350),'tags':k.required_skills.fillna('').map(clean),'firm':k.company.fillna('').astype(str).str.lower().str.strip(),'dept':'','src':'naukri2022_May'})
m=pd.DataFrame(json.load(open(K+'crawlfeeds/monster-india-jobs-dataset/versions/1/monster_india.json')))
m=m.drop_duplicates('url'); m=m[m.address_country.isin(['IN'])|m.address_country.isna()]
mo=pd.DataFrame({'t':pd.to_datetime(m.posted_at,errors='coerce'),'title':m.title.fillna('').map(clean),'d350':m.description.fillna('').map(clean).str.slice(0,350),'tags':m.skills.fillna('').map(clean),'firm':m.company_name.fillna('').astype(str).str.lower().str.strip(),'dept':m.occupational_category.fillna('').astype(str).str.lower(),'src':'monster2021'}).dropna(subset=['t'])
A=pd.concat([A,n22,mo],ignore_index=True)
A.to_pickle('data/panel_new.pkl')
print(A.groupby('src').agg(n=('t','size'),tmin=('t','min'),tmax=('t','max'),firms=('firm','nunique'),dlen=('d350',lambda s:int(s.str.len().median()))).to_string())
