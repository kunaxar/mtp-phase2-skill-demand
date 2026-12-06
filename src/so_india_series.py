"""Share of India respondents (who answered the question) using selected technologies, SO survey 2018-2025.
Source: HF mirror yeper/stack-overflow-developer-survey. Token-exact match with aliases; column names vary by year.
Caveat: question wording/answer options change across years; AI-tool question exists only 2023+; India sample is self-selected developers."""
import pandas as pd
T={'Python':({'Python'},'Language'),'JavaScript':({'JavaScript'},'Language'),
'AWS':({'AWS','Amazon Web Services (AWS)','Amazon Web Services'},'Platform|Tools'),'Azure':({'Microsoft Azure','Azure'},'Platform|Tools'),'Docker':({'Docker'},'Platform|Tools')}
out=[]
for y in range(2018,2026):
    d=pd.read_csv(f'data/so{y}.csv',low_memory=False)
    ind=d[d.Country.astype(str).str.contains('India',na=False)]
    r={'year':y,'india_n':len(ind)}
    for k,(al,kind) in T.items():
        cols=[c for c in d.columns if any(c.startswith(x) for x in kind.split('|')) and ('Worked' in c) and 'Desire' not in c and 'Want' not in c]
        used=pd.Series(False,index=ind.index); ans=pd.Series(False,index=ind.index)
        for c in cols:
            s=ind[c]; ans|=s.notna(); used|=s.fillna('').str.split(';').apply(lambda L:any(t.strip() in al for t in L))
        r[k+'_pct']=round(100*used.sum()/ans.sum(),1) if ans.sum() else None
    if 'AISelect' in d.columns:
        s=ind['AISelect'].dropna(); r['AI_use_pct']=round(100*s.str.startswith('Yes').sum()/len(s),1)
    out.append(r)
df=pd.DataFrame(out); df.loc[df.year==2018,"Docker_pct"]=None; df.to_csv('results/so_india_tech_use.csv',index=False); print(df.to_string(index=False))
