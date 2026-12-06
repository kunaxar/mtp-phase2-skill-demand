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
