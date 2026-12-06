"""Rule-based white-collar occupation grouping from job titles (pilot v0). Order matters: first match wins."""
import pandas as pd, re, random
R=[('software/IT',r'software|developer|programmer|java|\.net|php|python|android|web design|tester|qa\b|testing|devops|sysadmin|network|sap |database|dba|it support|technical lead|full stack|front.?end|back.?end'),
('data/analytics',r'data scien|analyst|analytics|business intelligence|\bbi\b|machine learning'),
('marketing/sales',r'account (manager|director|executive)|key account|\bkam\b'),
('finance/accounting',r'account|finance|audit|tax|banking|loan|credit|treasury|chartered accountant|payroll'),
('marketing/sales',r'marketing|seo|sales|business development|brand|digital|content|copywrit|social media|relationship manager'),
('HR/admin',r'\bhr\b|human resource|recruit|talent|admin|office|secretary|receptionist|executive assistant'),
('finance/accounting',r'investment|wealth|mutual fund|bank'),
('operations/management',r'manager|operations|project|product|consultant|supervisor|lead\b|head\b'),
('education/teaching',r'teacher|lecturer|professor|faculty|trainer|tutor'),
('excluded/blue-collar or ambiguous',r'driver|security guard|helper|technician|electrician|mechanic|walk.?in data entry|data entry|telecaller|delivery boy|cook|nurse|packer|customer care|customer support|customer service|voice process|bpo|\bcce\b|chef|checker|work from home|part time')]
def group(t):
    t=str(t).lower()
    if re.search(R[-1][1],t): return R[-1][0]
    for g,rx in R[:-1]:
        if re.search(rx,t): return g
    return 'unmapped'
if __name__=='__main__':
    n=pd.read_csv('data/naukri22k.csv',low_memory=False).drop_duplicates('uniq_id')
    n['occ']=n.jobtitle.map(group); print(n.occ.value_counts(normalize=True).round(3).to_string())
    n[['jobtitle','occ']].sample(50,random_state=7).to_csv('results/pilot_50_occupation_sample.csv',index=False)
    print(pd.read_csv('results/pilot_50_occupation_sample.csv').to_string())
