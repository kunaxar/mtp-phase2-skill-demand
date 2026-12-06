import subprocess,json,re
t=subprocess.run(['pdftotext','-layout','report/MTP_Phase2_Report_draft.pdf','-'],capture_output=True,text=True).stdout.split('\f')
titles=['Introduction','Literature Review','Problem Statement','Proposed Methodology','Phase 2 Work: Data Acquisition and Profiling','Phase 2 Work: Data Preparation, Occupation Mapping and Skill Extraction','Phase 2 Results: Pilot Analyses','Validity, Limitations and Ethics','Remaining Work and Plan','Bibliography','Appendix A: Reproducibility notes']
pg={}
for ti in titles:
    for i,p in enumerate(t):
        if i<3: continue
        if re.search(r'^\s*(Chapter \d+: )?'+re.escape(ti)+r'\s*$',p,re.M) and not re.search(r'\.{3}|\t',p.split(ti)[0][-5:]):
            pg[ti]=i+1;break
for i,p in enumerate(t):
    if i>3 and re.search(r'^\s*Chapter 6:',p,re.M): pg['Phase 2 Work: Data Preparation, Occupation Mapping and Skill Extraction']=i+1;break
json.dump(pg,open('report/pages.json','w')); print(pg)
