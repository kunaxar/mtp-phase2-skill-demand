"""Rule-based white-collar occupation grouping from job titles (v1, rules fixed after hand validation of 160 sampled titles). Order matters: first match wins."""
import pandas as pd, re, random
ITADM=r'(system|server|database|db|lotus|mongo|sql|linux|windows|unix|network|cloud|aws|azure|sap|oracle|storage|backup|sharepoint|jira|salesforce)\s*(administrator|admin)\b|\b(administrator|admin)\s*(l\d|engineer|support)'
ITX=r'hadoop|big ?data|\baws\b|azure|\bui\b|\bux\b|(?<![a-z])cloud(?![a-z])|\betl\b|embedded|firmware|vlsi|site reliability|\bsre\b|salesforce|sales force|hybris|netsuite|mainframe|\bai engineer|data engineer|\bml engineer|(system|systems|solution|application|functional|technical|service desk|sdet|test|it) analyst|sdet|selenium|automation (engineer|tester)|device driver|software|storage engineer|desktop support|magento|c\+\+|tibco|\bjda\b|techno ?functional|crm consultant|service desk|tech lead|kafka|\basic\b|\bmes\b|app support|\bl[123]\b|hardware|(it|application|infrastructure) (engineer|support|consultant)'
R=[('software/IT',ITADM),('software/IT',r'developer|programmer|java|\.net|php|python|android|web design|tester|qa\b|testing|devops|sysadmin|network|sap |database|dba|it support|technical lead|full stack|front.?end|back.?end|'+ITX),
('data/analytics',r'data scien|data analy|analytics|business intelligence|\bbi\b|machine learning|business analyst|statistic|research analyst|risk analyst'),
('finance/accounting',r'fp&a|fpa\b|\bar analyst|kyc|ledger|accounts? receivable|cost controller|commercial finance|\bdso\b|payroll'),
('marketing/sales',r'account (manager|director|executive)|key account|\bkam\b|\b(zsm|asm|rsm|nsm)\b|area sales'),
('finance/accounting',r'account|finance|audit|tax|banking|loan|credit|treasury|chartered accountant|payroll'),
('marketing/sales',r'marketing|\bseo\b|\bppc\b(?! dispatch)|sales|business development|brand|digital(?! signal)|content|copywrit|social media|relationship manager'),
('HR/admin',r'\bhr\b|human resource|recruit|talent|\badmin\b|\boffice\b(?! (of|management))|secretary|receptionist|executive assistant|front (office|desk)'),
('finance/accounting',r'investment|wealth|mutual fund|bank'),
('operations/management',r'manager|operations|project|product|consultant|supervisor|lead\b|head\b|analyst'),
('education/teaching',r'teacher|lecturer|professor|faculty|trainer(?! (cum )?(fitness|gym))|tutor'),
('excluded/blue-collar or ambiguous',r'(?<!device )driver|security guard|helper|technician|electrician|\bmechanic\b|walk.?in data entry|data entry|telecaller|delivery boy|cook|nurse|packer|customer care|customer support|customer service|voice process|bpo|\bcce\b|chef|checker|work from home|part time|personal trainer|photographer')]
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
