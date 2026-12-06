import pandas as pd, re, html
from occupation_rules import group
def clean(s): 
    s=html.unescape(str(s)); s=re.sub(r'<[^>]+>',' ',s); return re.sub(r'\s+',' ',s).lower()
BOIL=r'^job description\s*(send me jobs like this)?\s*'
def load2016(trunc=None):
    n=pd.read_csv('data/naukri22k.csv',low_memory=False).drop_duplicates('uniq_id')
    n['t']=pd.to_datetime(n.postdate,errors='coerce',utc=True).dt.tz_localize(None); n=n.dropna(subset=['t'])
    n['title']=n.jobtitle; desc=n.jobdescription.fillna('').map(clean).map(lambda x: re.sub(BOIL,'',x))
    if trunc: desc=desc.str.slice(0,trunc)
    n['txt']=(n.jobtitle.fillna('').map(clean)+' '+desc+(' '+n.skills.fillna('').map(clean) if not trunc else ''))
    n['org']=n.company; n['exp_years']=pd.to_numeric(n.experience.astype(str).str.extract(r'(\d+)')[0],errors='coerce')
    return n[['title','txt','t','org','exp_years']].assign(src='naukri2016')
def load2025(tags=True):
    d=pd.read_pickle('data/in2025.pkl').drop_duplicates('jobId')
    d['txt']=(d.title.fillna('')+' '+d.jobDescription.fillna('')+(' '+d.tagsAndSkills.fillna('') if tags else '')).map(clean)
    d['org']=d.companyName; d['exp_years']=d.minimumExperience
    return d[['title','txt','org','exp_years']].assign(src='naukri2025',t=pd.Timestamp('2025-09-27'))
def tag(df):
    df=df.copy(); df['occ']=df.title.map(group); return df
