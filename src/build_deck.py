import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_TICK_LABEL_POSITION, XL_CHART_TYPE, XL_LEGEND_POSITION
NAVY=RGBColor(0x23,0x37,0x3B); OR=RGBColor(0xEB,0x81,0x1B); GR=RGBColor(0x55,0x5F,0x61)
pr=Presentation(); pr.slide_width=Inches(13.333); pr.slide_height=Inches(7.5)
def slide(title,n):
    s=pr.slides.add_slide(pr.slide_layouts[6])
    tb=s.shapes.add_textbox(Inches(.6),Inches(.35),Inches(12.1),Inches(.9)); tf=tb.text_frame; tf.word_wrap=True
    r=tf.paragraphs[0].add_run(); r.text=title; r.font.size=Pt(30); r.font.bold=True; r.font.color.rgb=NAVY; r.font.name='Calibri'
    ln=s.shapes.add_shape(1,Inches(.6),Inches(1.2),Inches(1.2),Inches(.06)); ln.fill.solid(); ln.fill.fore_color.rgb=OR; ln.line.fill.background()
    ft=s.shapes.add_textbox(Inches(12),Inches(7),Inches(1),Inches(.3)).text_frame; ft.text=str(n); ft.paragraphs[0].runs[0].font.size=Pt(11); ft.paragraphs[0].runs[0].font.color.rgb=GR
    return s
def bullets(s,items,x=.6,y=1.5,w=12,h=5.2,sz=20):
    tf=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)).text_frame; tf.word_wrap=True
    for i,t in enumerate(items):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); r=p.add_run(); r.text='•  '+t; r.font.size=Pt(sz); r.font.color.rgb=NAVY; p.space_after=Pt(10)
def note(s,t,y=6.55):
    tf=s.shapes.add_textbox(Inches(.6),Inches(y),Inches(12),Inches(.5)).text_frame; tf.word_wrap=True
    r=tf.paragraphs[0].add_run(); r.text=t; r.font.size=Pt(13); r.italic=True; r.font.color.rgb=GR
def img(s,p,x,y,w=None,h=None):
    s.shapes.add_picture(p,Inches(x),Inches(y),width=Inches(w) if w else None,height=Inches(h) if h else None)
def bar(s,cats,vals,x,y,w,h,name,color=OR,fmt='0.0'):
    cd=CategoryChartData(); cd.categories=cats; cd.add_series(name,vals)
    ch=s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED,Inches(x),Inches(y),Inches(w),Inches(h),cd).chart
    ch.has_legend=False; ch.has_title=True; ch.chart_title.text_frame.text=name; ch.chart_title.text_frame.paragraphs[0].runs[0].font.size=Pt(14)
    pl=ch.plots[0]; pl.has_data_labels=True; pl.data_labels.number_format=fmt; pl.data_labels.number_format_is_linked=False; pl.data_labels.font.size=Pt(11)
    pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb=color
    ch.category_axis.tick_label_position=XL_TICK_LABEL_POSITION.LOW; ch.category_axis.reverse_order=True; ch.category_axis.tick_labels.font.size=Pt(11); ch.value_axis.tick_labels.font.size=Pt(10); ch.value_axis.has_major_gridlines=False
# 1
s=pr.slides.add_slide(pr.slide_layouts[6])
for t,sz,b,y,c in [("Technological Change and Skill Demand Shifts in India's White-Collar Occupations",36,True,2.0,NAVY),("Evidence from Online Job Vacancies",24,False,3.5,OR),("Master's Thesis Project, Phase 2 progress",20,False,4.4,GR),("Kunal Vardani  |  IIIT Gwalior  |  Supervisor: Prof. Manoj Patwardhan",18,False,5.0,GR)]:
    tf=s.shapes.add_textbox(Inches(.8),Inches(y),Inches(11.7),Inches(1.4)).text_frame; tf.word_wrap=True; r=tf.paragraphs[0].add_run(); r.text=t; r.font.size=Pt(sz); r.font.bold=b; r.font.color.rgb=c
# 2
s=slide('Phase 1 recap: question, base papers, objectives',1)
bullets(s,["Central question: which skills and white-collar occupations in India changed most around successive technology events, and can earlier patterns help project emerging technologies?","Primary base paper: Chen, Liu & Xue (2026), skill demand from online postings and digital change. Secondary: Kathuria & Dev (2024), Indian skill intensity, education as proxy.","O1 rising and declining skills. O2 rank occupations by skill change. O3 test shifts after six events, exposed vs less-exposed. O4 project emerging skills from past adoption (S-curve).","O5 (added after supervisor feedback): radical vs incremental change; which skills and occupations are shock-affected and which are not. Software/IT 3.18 pp, data 1.93, finance 1.00, ops 0.95, education 0.85, marketing 0.67, HR 0.56; DevOps, GenAI, Power BI, collaboration tools emerge as new skills."],sz=19)
# 2b events
s=slide('Six technology events (Phase 1) and Phase 2 status',2)
rows=[('Digital India','Jul 2015','Not yet run'),('Jio 4G and UPI','Sep and Dec 2016','Pilot run (Sep 2016)'),('GST Network','Jul 2017','Not yet run'),('COVID-19','Mar 2020','Pilot run (Naukri 2020): no effect found'),('5G rollout','Oct 2022','Needs 2023+ data'),('ChatGPT','30 Nov 2022','Pre/post needs 2023+ data; 2025 snapshot profiled')]
tb=s.shapes.add_table(7,3,Inches(.6),Inches(1.6),Inches(12),Inches(4.2)).table
for j,h in enumerate(['Event','Date','Phase 2 status']): tb.cell(0,j).text=h
for i,r in enumerate(rows,1):
    for j,v in enumerate(r): tb.cell(i,j).text=v
for r_ in tb.rows:
    for c in r_.cells:
        for p in c.text_frame.paragraphs:
            for rr in p.runs: rr.font.size=Pt(18)
note(s,'Same six events as the Phase 1 slides. Only the Sept 2016 window could be run on the data obtained.',y=6.2)
# 3
s=slide('Data obtained and profiled',3)
bar(s,['Naukri 2015-17','Naukri 2020 (Kaggle)','Indeed 2020 (Kaggle)','Naukri Sept 2025','White-collar mapped 2015-17','White-collar mapped 2020','White-collar mapped 2025'],[21977,30000,5000,97679,15729,19973,66204],.6,1.5,7.2,4.6,'Number of ads',fmt='#,##0')
bullets(s,["Kaggle account created; Kaggle originals used where they hold Indian ads, Hugging Face copies for 2025 and Stack Overflow","2015-17: Nov 2015 to Jan 2017, uneven months","2025: uploads of 23 to 31 Sept 2025","Stack Overflow survey, India, 2018 to 2025","Kaggle originals downloaded: Naukri 22K, Naukri 2020, Indeed 2020. LinkedIn sets have almost no India rows"],x=8,y=1.7,w=5,sz=17)
note(s,'LinkedIn 2023-24: 742 India postings. 1.3M LinkedIn: no India rows. Both profiled only.')
# 4
s=slide('Pipeline',4)
img(s,'figures/f1_framework.png',.8,1.5,w=11.7)
# 5
s=slide('Occupation mapping and skill dictionary',5)
bullets(s,["Rule-based title mapping into 7 white-collar groups plus other; about 24-26% of titles stay unmapped","23 skill groups (cloud, SAP/ERP, Python, ML, generative AI, Tally/GST and others) matched in ad text","Equal-length text: title + first 350 characters, because 2015-17 ads are 4x longer (median 1,690 vs 409 characters)","A skill counts as robust only if its sign holds on equal-length and full text (18 of 23 do)","Not yet done: scoring the mapping and validating the dictionary on hand-coded ads"],sz=19)
img(s,'figures/f3_occupation_shares.png',8.6,4.3,w=4.4)
# 6
sk=pd.read_csv('results/skill_change_overall_2016_2025_len350.csv').sort_values('diff_pp')
sel=pd.concat([sk.head(5),sk.tail(8)])
s=slide('RQ1: Which skills rose and fell, 2015-17 to 2025',6)
bar(s,list(sel.skill),[float(v) for v in sel.diff_pp],.6,1.4,8,5.2,'Change in share of ads (pp)',fmt='+0.0;-0.0')
bullets(s,["Up: cloud +5.6, SAP/ERP +5.2, DevOps +2.6, Python +2.0, generative AI from 0.03% to 0.87%","Down: mobile apps, SQL, Java, e-commerce","Equal-length text; confidence intervals in the report"],x=8.8,y=1.7,w=4.2,sz=16)
note(s,'Two Naukri snapshots from different crawls: differences mix demand change and sample change.')
# 7
oc=pd.read_csv('results/occupation_change_index_len350.csv'); print(oc.columns.tolist())
so=pd.read_csv('results/shock_by_occupation.csv').rename(columns={'Unnamed: 0':'occ'})
s=slide('RQ5: Shock exposure by occupation',7)
bar(s,list(so.occ),[float(v) for v in so.shock_mean_abs_pp],.6,1.4,6.3,4.8,'Mean absolute change in skill share (pp)',fmt='0.00')
img(s,'figures/f9_shock_heatmap.png',7.0,1.5,w=6.0)
note(s,'Software/IT is shocked most, data second. The dictionary is technical, so it understates change in marketing and HR.')
# 8
sx=pd.read_csv('results/shock_by_skill.csv').rename(columns={'Unnamed: 0':'skill'})
s=slide('Radical vs incremental: shape of change by skill',8)
bullets(s,["Radical-type (emergence): share was 1% or less, grew 2.9x or more, significant: DevOps, generative AI, Power BI, collaboration tools","Incremental-type (gradual shift): existing families gaining or losing weight: cloud +5.6, SAP/ERP +5.2, mobile -2.9, SQL -2.6, Java -2.4","Framing from Ettlie et al. 1984, Dewar & Dutton 1986, Tushman & Anderson 1986, Henderson & Clark 1990","The labelling rule and cut-offs are my working proxy, not a test from those papers"],sz=18,w=7.2)
e=sx[sx.pattern.str.startswith('emergence')]
bar(s,list(e.skill),[float(v) for v in e.share2025/e.share2016.clip(lower=.01)],8.2,1.6,4.8,3.2,'Growth multiple, 2015-17 to 2025',fmt='0.0"x"')
# 9
s=slide('RQ3: Jio 4G / UPI pilot (Sept 2016) and placebo test',9)
img(s,'figures/f6_placebo.png',.6,1.5,w=7.4)
bullets(s,["Jio split: 5 skills significant (cloud, ML, SAP up; digital marketing down)","Placebo splits with no event: 11, 7 and 10 significant skills","So the event-specific claim is not supported; the file drifts over time","Next: within-source windows, matched employer mix, 2020 and 2023+ datasets"],x=8.2,y=1.6,w=4.8,sz=16)
# covid
cv=pd.read_csv('results/covid_window_naukri2020.csv'); pa=pd.read_csv('results/skill_path_three_periods.csv').rename(columns={'Unnamed: 0':'skill'}).set_index('skill')
s=slide('RQ3: COVID-19 window and the 2015-17 / 2020 / 2025 path',10)
sk=['cloud (aws/azure/gcp)','python','devops/docker/k8s','sap/erp','javascript/react','generative AI/LLM']
cd=CategoryChartData(); cd.categories=['cloud','python','devops','sap/erp','javascript','gen AI']
for col,nm in [('naukri2015_17','2015-17'),('naukri2020','2020'),('naukri2025','2025')]: cd.add_series(nm,[float(pa.loc[k,col]) for k in sk])
ch=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,Inches(.6),Inches(1.5),Inches(7.2),Inches(4.8),cd).chart
ch.has_legend=True; ch.legend.position=XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout=False; ch.has_title=True; ch.chart_title.text_frame.text='Share of white-collar ads naming the skill (%)'; ch.chart_title.text_frame.paragraphs[0].runs[0].font.size=Pt(14)
for sr,c in zip(ch.plots[0].series,[GR,NAVY,OR]): sr.format.fill.solid(); sr.format.fill.fore_color.rgb=c
ch.value_axis.has_major_gridlines=False
bullets(s,["Lockdown split (24 Mar 2020), Naukri 2020: 1 significant skill (SQL falls); placebo split 20 Feb: 8","Only 1,646 ads after the lockdown date: cannot rule an effect out","Cloud, DevOps, Python rise in both steps; generative AI appears only after 2020"],x=8.1,y=1.7,w=4.9,sz=16)
# 10
s=slide('RQ4: Technology use in India and diffusion backtest',11)
img(s,'figures/f7_so_series.png',.5,1.5,w=6.5)
img(s,'figures/f8_backtest.png',7.1,1.5,w=5.8)
note(s,'Python 29% to 57%, AWS 25% to 52%, AI tools 46% (2023) to 87% (2025). Logistic fits did not beat last-value; 2021 question redesign. No forecast offered.',y=6.2)
# 11
s=slide('Hypothesis status and caveats',12)
bullets(s,["H1 digital skills rise: partly consistent (clerical decline untested)","H2 exposed occupations change more: not tested; no independent exposure measure yet","H3 S-shaped diffusion: neither supported nor refuted; data too thin","H4 exposure differs, new tech enters as new skills: partly consistent, descriptive","Caveats: mirror data, different crawls, text length, unvalidated dictionary, no clustered errors"],sz=19)
# 12
s=slide('Remaining work',13)
bullets(s,["Find Indian data for 2021 to 2024 (LinkedIn Kaggle sets have almost none); extend the COVID window","Validate dictionary on about 200 hand-coded ads; map to ESCO and O*NET; add clerical skills","Score occupation mapping; supervised classifier; NCO-2015 crosswalk","Event analysis with placebo dates and matched mix; independent AI exposure index","Bass model, JobSpeak and Trends series; documented literature search for the gap"],sz=19)
# 13
s=slide('Key references',14)
bullets(s,["Chen, Liu & Xue (2026), Economic Modelling 164 (primary base paper)","Deming & Noray (2020), Quarterly Journal of Economics 135(4)","Colombo & Marcato (2023), Int. Journal of Manpower 44(9)","Kathuria & Dev (2024), Indian Journal of Labour Economics 67(3) (secondary base paper)","Autor, Levy & Murnane (2003), QJE 118(4)","Henderson & Clark (1990), Administrative Science Quarterly 35(1)","Tushman & Anderson (1986), ASQ 31(3); Dewar & Dutton (1986), Management Science 32(11); Ettlie, Bridges & O'Keefe (1984), Management Science 30(6)","Code and results: GitHub repository (link in report)"],sz=17)
pr.save('report/MTP_Phase2_Slides.pptx')
