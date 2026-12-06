"""RQ4 exploratory: logistic diffusion fits to SO India usage shares (2019-2025) with rolling-origin 1-step backtests vs baselines.
Only 7 points per series and a 2021 question redesign: indicative, not a forecast."""
import pandas as pd, numpy as np
s=pd.read_csv('results/so_india_tech_use.csv').set_index('year')
def fit(y,x,Kgrid=np.linspace(0.6,1.0,9)):
    best=None
    for K in Kgrid:
        for r in np.linspace(0.1,2,40):
            for t0 in np.linspace(x.min()-4,x.max()+6,60):
                p=K/(1+np.exp(-r*(x-t0))); e=((p-y)**2).sum()
                if best is None or e<best[0]: best=(e,K,r,t0)
    return best[1:]
out=[]
for col in ['Python_pct','AWS_pct','Azure_pct','Docker_pct']:
    y=s[col].dropna()/100; x=y.index.values.astype(float); yv=y.values
    errs={'logistic':[],'last_value':[],'linear':[]}
    for i in range(4,len(y)):
        K,r,t0=fit(yv[:i],x[:i]); f=K/(1+np.exp(-r*(x[i]-t0)))
        errs['logistic'].append(abs(f-yv[i])); errs['last_value'].append(abs(yv[i-1]-yv[i]))
        c=np.polyfit(x[:i],yv[:i],1); errs['linear'].append(abs(np.polyval(c,x[i])-yv[i]))
    K,r,t0=fit(yv,x); out.append(dict(series=col.replace('_pct',''),n_points=len(y),K=round(K,2),r=round(r,2),midpoint_year=round(t0,1),mae_logistic_pp=round(100*np.mean(errs['logistic']),1),mae_last_value_pp=round(100*np.mean(errs['last_value']),1),mae_linear_pp=round(100*np.mean(errs['linear']),1),n_backtests=len(errs['logistic'])))
d=pd.DataFrame(out); d.to_csv('results/diffusion_backtest.csv',index=False); print(d.to_string(index=False))
