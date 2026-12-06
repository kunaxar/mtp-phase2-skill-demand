"""O1 within software/IT ads only (the one group large in every snapshot), 2023 vs 2024 vs 2025. Writes results/v4_o1_within_IT.csv"""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd, numpy as np
M={p:pd.read_pickle(f'data/mat_{p}.pkl') for p in ['naukri23','naukri23apr','naukri24jan','naukri24jun','naukri25']}
S=M['naukri23']['skills']
def g(ps,grp):
    return np.vstack([M[p]['short'][M[p]['occ']==grp] for p in ps])
out=None
for grp in ['software/IT','operations/management']:
    A=g(['naukri23','naukri23apr'],grp);B=g(['naukri24jan','naukri24jun'],grp);C=g(['naukri25'],grp)
    print(grp,len(A),len(B),len(C))
    def two(a,b):
        pa,pb=a.mean(0),b.mean(0); se=np.sqrt(pa*(1-pa)/len(a)+pb*(1-pb)/len(b)); return (pb-pa)*100,(pb-pa)/np.where(se==0,1,se)
    d1,z1=two(A,B); d2,z2=two(B,C); d3,z3=two(A,C)
    R=pd.DataFrame({'group':grp,'skill':S,'y23':A.mean(0)*100,'y24':B.mean(0)*100,'y25':C.mean(0)*100,'d23_24':d1,'z23_24':z1,'d24_25':d2,'z24_25':z2,'d23_25':d3,'z23_25':z3}).round(2)
    out=R if out is None else pd.concat([out,R])
    sig=np.abs(z3)>2.99
    print(' sig 23->25:',sig.sum(),'sign same 23->24:',(sig&(np.sign(d1)==np.sign(d3))).sum(),'; sig 23->24:',(np.abs(z1)>2.99).sum(),'; monotone (23<24<25 or >) among sig:',(sig&(((R.y23<R.y24)&(R.y24<R.y25))|((R.y23>R.y24)&(R.y24>R.y25))).values).sum(),' corr d23_24,d24_25',np.corrcoef(d1,d2)[0,1].round(2))
    print(R.sort_values('d23_25')[['skill','y23','y24','y25','d23_25']].to_string())
out.to_csv('results/v4_o1_within_group.csv',index=False)
