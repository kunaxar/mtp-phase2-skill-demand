"""Pre/post Sept-2016 (Jio 4G + UPI) keyword-share comparison on Naukri 22K (HF mirror of PromptCloudHQ sample).
Descriptive only. Keyword dictionary is a starting list, not a validated taxonomy."""
import pandas as pd, re, math, json
n=pd.read_csv('data/naukri22k.csv',low_memory=False)
n['t']=pd.to_datetime(n.postdate,errors='coerce',utc=True)
n=n.dropna(subset=['t']).drop_duplicates('uniq_id')
n['txt']=(n.jobtitle.fillna('')+' '+n.jobdescription.fillna('')+' '+n.skills.fillna('')).str.lower()
KW={'digital marketing':r'digital marketing|seo\b|sem\b|social media','payments/fintech':r'payment|upi|wallet|fintech|mobile banking',
'mobile/android/ios':r'android|\bios\b|mobile app','cloud/aws':r'\baws\b|cloud|azure','data analytics':r'analytics|data analysis|\bsql\b|tableau|power bi',
'machine learning/ai':r'machine learning|\bai\b|artificial intelligence|deep learning|data scientist','big data/hadoop':r'hadoop|big data|spark',
'java':r'\bjava\b','python':r'\bpython\b','sap/erp':r'\bsap\b|\berp\b','excel':r'\bexcel\b','tally/gst':r'tally|\bgst\b','ecommerce':r'e-?commerce'}
pre=n[(n.t>='2015-11-01')&(n.t<'2016-09-01')]; post=n[(n.t>='2016-10-01')&(n.t<'2017-02-01')]
rows=[]
for k,rx in KW.items():
    a=pre.txt.str.contains(rx,regex=True).sum(); b=post.txt.str.contains(rx,regex=True).sum()
    p1,p2=a/len(pre),b/len(post); p=(a+b)/(len(pre)+len(post))
    se=math.sqrt(p*(1-p)*(1/len(pre)+1/len(post))) or 1e-9
    rows.append(dict(skill=k,pre_n=int(a),pre_pct=round(100*p1,2),post_n=int(b),post_pct=round(100*p2,2),diff_pp=round(100*(p2-p1),2),z=round((p2-p1)/se,1)))
r=pd.DataFrame(rows).sort_values('z',ascending=False)
r.to_csv('results/naukri22k_pre_post_sep2016.csv',index=False)
print(len(n),'unique rows; pre',len(pre),'post',len(post)); print(r.to_string(index=False))
print(pre.industry.value_counts(normalize=True).head(4).round(3).to_dict()); print(post.industry.value_counts(normalize=True).head(4).round(3).to_dict())
