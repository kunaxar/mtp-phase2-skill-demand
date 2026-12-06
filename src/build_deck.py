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
    ft=s.shapes.add_textbox(Inches(12),Inches(7),Inches(1),Inches(.3)).text_frame; ft.text=str(len(pr.slides)); ft.paragraphs[0].runs[0].font.size=Pt(11); ft.paragraphs[0].runs[0].font.color.rgb=GR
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
bullets(s,["Central question: which skills and white-collar occupations in India changed most around successive technology events, and can earlier patterns help project emerging technologies?","Primary base paper: Chen, Liu & Xue (2026), skill demand from online postings and digital change. Secondary: Kathuria & Dev (2024), Indian skill intensity, education as proxy.","O1 rising and declining skills. O2 rank occupations by skill change. O3 test shifts after six events, exposed vs less-exposed. O4 project emerging skills from past adoption (S-curve).","O5 (added after supervisor feedback): radical vs incremental change; which skills and occupations are shock-affected and which are not. Data 3.39 pp, software/IT 3.31, finance 0.90, ops 0.88, education 0.85, marketing 0.67, HR 0.45; DevOps, GenAI, ML, Power BI, collaboration tools meet the emergence rule."],sz=19)
# 2b events
s=slide('Six technology events (Phase 1) and Phase 2 status',2)
rows=[('Digital India','Jul 2015','No earlier data: descriptive only'),('Jio 4G and UPI','Sep and Dec 2016','Placebo splits: not event-specific'),('GST Network','Jul 2017','Naukri 2015-17 vs 2019-20: no benchmark pass'),('COVID-19','Mar 2020','Naukri and Indeed: exposed +1.3 pp, not above random skills'),('5G rollout','Oct 2022','Naukri 2020 vs Mar 2023 (short text): no effect'),('ChatGPT','30 Nov 2022','Naukri 2020 vs 2023 and 2025: no exposed gap')]
tb=s.shapes.add_table(7,3,Inches(.6),Inches(1.6),Inches(12),Inches(4.2)).table
for j,h in enumerate(['Event','Date','Phase 2 status']): tb.cell(0,j).text=h
for i,r in enumerate(rows,1):
    for j,v in enumerate(r): tb.cell(i,j).text=v
for r_ in tb.rows:
    for c in r_.cells:
        for p in c.text_frame.paragraphs:
            for rr in p.runs: rr.font.size=Pt(18)
note(s,'Same six events as the Phase 1 slides. Events tested with same-platform samples, difference-in-differences and benchmarks.',y=6.2)
# 3
s=slide('Data obtained and profiled',3)
bar(s,['Naukri 2015-17','Naukri 2020 (two files)','Indeed 2020','Naukri Sept 2025','White-collar 2015-17','White-collar Dec19-Mar20','White-collar 2025'],[21977,29570+29847,5000,97679,15960,24876,68562],.6,1.5,7.2,4.6,'Number of ads',fmt='#,##0')
bullets(s,["Kaggle account created; Kaggle originals used where they hold Indian ads, Hugging Face copies for 2025 and Stack Overflow","2015-17: Nov 2015 to Jan 2017, uneven months","2025: uploads of 23 to 31 Sept 2025","Stack Overflow survey, India, 2018 to 2025","Added today: Monster 2019, Naukri Oct-Dec 2020, Indeed 2021, Naukri Mar 2023, LinkedIn India 2023-24, AIOE exposure file"],x=8,y=1.7,w=5,sz=17)
note(s,'Nine samples in the analysis. Oct-Dec 2020 has 3,308 white-collar ads; Mar 2023 text is about 90 characters; LinkedIn India has 744.')
# 4
s=slide('Pipeline',4)
img(s,'figures/f1_framework.png',.8,1.5,w=11.7)
# 5
s=slide('Occupation mapping and skill dictionary',5)
bullets(s,["Rule-based title mapping into 7 groups, hand-checked on 140 titles: 79% then 87% correct after fixing rules; about 22% unmapped","27 skill groups matched in ad text; I read 324 sampled matches: 26 of 27 groups at 9 to 12 of 12; generative AI was 4 of 12, fixed to 12 of 12","Equal-length text: title + first 350 characters, because 2015-17 ads are 4x longer (median 1,690 vs 409 characters)","A skill counts as robust only if its sign holds on equal-length and full text (18 of 23 do)","Limit: one reader judged the samples; recall not measured"],sz=19)
img(s,'figures/f3_occupation_shares.png',8.6,4.6,w=4.2)
# 6
sk=pd.read_csv('results/skill_change_overall_2016_2025_len350.csv').sort_values('diff_pp')
sel=pd.concat([sk.head(5),sk.tail(8)])
s=slide('RQ1: Which skills rose and fell, 2015-17 to 2025',6)
bar(s,list(sel.skill),[float(v) for v in sel.diff_pp],.6,1.4,8,5.2,'Change in share of ads (pp)',fmt='+0.0;-0.0')
bullets(s,["Up: cloud +6.7, SAP/ERP +5.0, DevOps +3.0, Python +2.6, generative AI from 0.01% to 1.07%","Down: mobile apps, SQL, Java, e-commerce","Equal-length text; confidence intervals in the report"],x=8.8,y=1.7,w=4.2,sz=16)
note(s,'Two Naukri snapshots from different crawls: differences mix demand change and sample change.')
# 7
oc=pd.read_csv('results/occupation_change_index_len350.csv'); print(oc.columns.tolist())
so=pd.read_csv('results/shock_by_occupation.csv').rename(columns={'Unnamed: 0':'occ'})
s=slide('RQ5: Shock exposure by occupation',7)
bar(s,list(so.occ),[float(v) for v in so.shock_mean_abs_pp],.6,1.4,6.3,4.8,'Mean absolute change in skill share (pp)',fmt='0.00')
img(s,'figures/f9_shock_heatmap.png',7.0,1.5,w=6.0)
note(s,'Data/analytics (3.39 pp) and software/IT (3.31) are shocked most. The dictionary is technical, so it understates change in marketing and HR.')
# 8
sx=pd.read_csv('results/shock_by_skill.csv').rename(columns={'Unnamed: 0':'skill'})
s=slide('Radical vs incremental: shape of change by skill',8)
bullets(s,["Radical-type (emergence): share was 1% or less, grew 2.9x or more, significant: DevOps, generative AI, ML, Power BI, collaboration tools","Incremental-type (gradual shift): existing families gaining or losing weight: cloud +6.7, SAP/ERP +5.0, mobile -2.9, Java -2.4, SQL -2.2","Framing from Ettlie et al. 1984, Dewar & Dutton 1986, Tushman & Anderson 1986, Henderson & Clark 1990","The labelling rule and cut-offs are my working proxy, not a test from those papers"],sz=18,w=7.2)
e=sx[sx.pattern.str.startswith('emergence')]
bar(s,list(e.skill),[float(v) for v in e.share2025/e.share2016.clip(lower=.01)],8.2,1.6,4.8,3.2,'Growth multiple, 2015-17 to 2025',fmt='0.0"x"')
# 9
s=slide('RQ3: Jio 4G / UPI pilot (Sept 2016) and placebo test',9)
img(s,'figures/f6_placebo.png',.6,1.5,w=7.4)
bullets(s,["Jio split: 6 skills significant (cloud, SAP up)","Placebo splits with no event: 11, 9 and 10 significant skills","So the event-specific claim is not supported; the file drifts over time","Same-platform windows with benchmarks for all events: slides 11 to 14"],x=8.2,y=1.6,w=4.8,sz=16)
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
bullets(s,["Lockdown split (24 Mar 2020), Naukri 2020: 2 significant skills; placebo split 20 Feb: 8","Only 1,679 ads after the lockdown date: cannot rule an effect out (see next slides)","Cloud, DevOps, Python rise in both steps; generative AI appears only after 2020"],x=8.1,y=1.7,w=4.9,sz=16)
# new: O1 path
s=slide('O1: skill path across nine samples',0)
img(s,'figures/f10_skill_path.png',.5,1.45,w=8.4)
bullets(s,["Same platform (Naukri 2015-17, 2020, Oct-Dec 2020, 2025): cloud 1.7, 4.3, 9.1, 8.2%","Generative AI: 0.01% before 2020, about 1% in 2025","Remote/hybrid work rises across 2020 on Naukri (+1.6 pp) and Indeed (+1.7 pp)","Other platforms differ in level: read within platform"],x=9.0,y=1.6,w=4.0,sz=15)
note(s,'27 skill groups, equal-length text, white-collar titles. 30,000-ad cap per sample.')
# new: O3
ed=pd.read_csv('results/v2_event_did.csv'); ed=ed[ed.exposure=='digital-intensity top3']
s=slide('O3: exposed vs less-exposed, six events',0)
img(s,'figures/f11_event_did.png',.5,1.45,w=7.4)
bullets(s,["Method: difference-in-differences on event-relevant skills, bootstrap 95% interval","Benchmark: random sets of skills and within-period placebo","COVID (Naukri): +1.34 pp [0.89, 1.78], but 84th percentile of random skill sets: general digital drift","GST -0.71 (wrong sign); 5G -0.64; ChatGPT -0.03, AI-exposure version -0.29 [-0.88, 0.25]","Conclusion: no event-specific effect is distinguishable"],x=8.1,y=1.5,w=5.0,sz=14)
note(s,'Cross-crawl comparisons: descriptive. Digital India and Jio have no earlier sample.',y=6.3)
# new: O2
s=slide('O2: occupations ranked by skill-profile change',0)
img(s,'figures/f5_occupation_index.png',.5,1.45,w=6.4)
img(s,'figures/f12_occ_index_periods.png',7.0,1.6,w=6.0)
note(s,'Software/IT 0.249 is first and clear; data/analytics 0.094 and operations 0.070 overlap. Middle ranks are not stable across period pairs; no link with AI exposure score (Spearman -0.03, 7 groups).',y=6.2)
# new: add-ons
s=slide('O4 and O5 add-ons',0)
bullets(s,["O4: logistic scenarios on the vacancy shares: cloud about 10-11% and generative AI about 1.5% of ads by 2028. Illustrative: the fit under-predicts generative AI (0.6 vs 1.0 observed) and over-predicts ML","O5: emergence rule depends on cut-offs: 3 skills (DevOps, generative AI, remote/hybrid) at the strictest, 12 at the loosest","Affected vs not: software/IT 22 of 27 skills changed significantly, operations 12, data 9, marketing 9, finance 5, HR and education 2 each","These are small add-ons, not full analyses"],sz=19)
# 10
s=slide('RQ4: Technology use in India and diffusion backtest',11)
img(s,'figures/f7_so_series.png',.5,1.5,w=6.5)
img(s,'figures/f8_backtest.png',7.1,1.5,w=5.8)
note(s,'Python 29% to 57%, AWS 25% to 52%, AI tools 46% (2023) to 87% (2025). Logistic fits did not beat last-value; 2021 question redesign. No forecast offered.',y=6.2)
# 11
s=slide('Robustness: employer clustering, matched samples, controls',0)
bullets(s,["All ads used (no 30,000 cap); intervals resample employers, not ads","COVID (Naukri): +1.34 baseline, +1.23 reweighted, +1.06 balanced employers, +0.96 both; every interval above zero; regression with occupation fixed effects +1.25 [0.63, 1.86]","But the 81st to 83rd percentile of random skill sets: a general digital drift, concentrated in software/IT ads (+2.0 pp)","GST, 5G, ChatGPT: signs flip or vanish in the balanced-employer design; AI exposure shows no earlier movement","O1: 24 of 27 skill changes stay significant under employer clustering (intervals about 2x wider); within the 239 employers present in both years, 21 of 27 keep the sign (cloud, DevOps, ML, GenAI hold)","COVID result depends on software/IT: drop it from the exposed group and the effect reverses (-1.12)","Rule check: leadership (+1.70 to +0.40) and project mgmt (+1.10 to -0.65) change with stricter wording, so they are not claimed"],sz=15)
note(s,'Balanced design keeps only 106 to 839 employers present in both periods. After Bonferroni/Holm across six events, COVID (Naukri) and ChatGPT-to-2025 stay significant, but neither beats random skill sets.',y=6.4)
s=slide('Added data: three more Naukri snapshots (2023-24)',0)
bullets(s,["Added free Kaggle crawls: Apr 2023 (88,413 white-collar ads), Jan 2024 (36,004), Jun 2024 (54,197): +178,614 ads, 2.4 times the earlier 2023 sample","2024 crawls are IT-heavy (75% software/IT, almost no finance, marketing or HR), so O2 and O3 cannot be re-run on them","O1 inside software/IT (about 66,000 ads in 2023, 67,000 in 2024, 25,000 in 2025): 15 of 27 skills change 2023 to 2025, only 7 move in a straight line through 2024","Changes 2023-24 and 2024-25 are negatively correlated (-0.57): single snapshots are noisy. Generative AI rises steadily (0.01, 0.18, 0.78%)","Second batch: Naukri May 2022 (22,333 white-collar ads) and Monster 2021 (10,306). Same-site COVID check on Monster: +3.33 pp, 94th percentile of random skill sets (digital shift, not COVID-specific). ChatGPT/5G May22 to 2023: no effect, mix differs","More volume did not strengthen O2 or O3; it showed how crawl-dependent they are"],sz=17)
note(s,'Two crawls from the same month (Mar and Apr 2023) already differ by 0.28 pp on average, 1.8 pp for SAP/ERP.')
s=slide('Implementation problems and how each was handled',0)
bullets(s,["Different crawls and platforms: one ad panel, each source de-duplicated on its own id; comparisons kept descriptive","Short text (90 characters) in 2023-24 Naukri: equal-length comparison is the main one; a skill is robust only if its sign holds in both lengths","Category-skewed crawls (2024 and May 2022 are 70-75% software/IT): used only inside software/IT, with a same-month placebo (Mar vs Apr 2023)","Dictionary rule dependence (leadership, project management): tightened-rule re-run and hand check (32 of 36 correct); not interpreted","Many tests: employer-clustered intervals, Bonferroni/Holm, random-skill-set benchmark","Tooling: Kaggle login and client failures, GitHub uploads via browser; handled with token plus python client, Hugging Face copies, size-verified uploads","Validation limit: one reader only; second coder is future work"],sz=15)
note(s,'Raw data are not in the repository (licences); sources and run steps are in the README.')
s=slide('What this means for managers',0)
bullets(s,["Hiring: cloud (+6.6 pp), DevOps, Python and SAP/ERP are asked for far more than in 2016; Java, SQL and mobile app skills far less","Training: the change sits in software/IT and data/analytics; other white-collar groups moved much less","Events: COVID-19 lifted digital-skill wording, but no more than random skills; do not plan around a single event as the cause","Generative AI: about 1% of 2025 ads, from almost zero; early adoption in a few roles, not yet a broad change","Forecasts: a last-value assumption beat S-curve projections in the backtest; use current ad data, not a fitted curve"],sz=19)
s=slide('O4: leave-last-out backtest of the projections',0)
bullets(s,["Fit on 2016, 2019-20 and Oct-Dec 2020 Naukri samples; predict September 2025, six skills","Mean absolute error (points): last value 0.68; linear 1.54; logistic with tight ceiling 1.31, looser ceilings 3.04 and 4.86","Logistic overshoots cloud and DevOps; generative AI cannot be fitted (zero before 2023)","Reading: projections are scenario ranges, not forecasts; only 3 training points per skill"],sz=19)

s=slide('Hypothesis status and caveats',12)
bullets(s,["H1 digital skills rise: consistent for cloud, DevOps, Python, ML, generative AI (clerical decline untested)","H2 exposed occupations change more: software/IT yes; no event-specific gap; AI exposure score unrelated to the index","H3 S-shaped diffusion: scenarios only, no out-of-sample support","H4 new tech enters as new skills: generative AI, DevOps, remote work clearest","Caveats: different crawls and platforms, short 2023 text, small Oct-Dec 2020 sample, one-reader validation"],sz=19)
# 12
s=slide('Remaining work',13)
bullets(s,["Larger 2022-24 Indian sample with long text for clean 5G and ChatGPT windows","Employer-clustered errors and matched-employer event design","Clerical skill group, ESCO/O*NET mapping, recall check, second coder","Supervised title classifier and NCO-2015 crosswalk","India-specific AI exposure score; out-of-sample tests for scenarios"],sz=19)
# 13
s=slide('Key references',14)
bullets(s,["Chen, Liu & Xue (2026), Economic Modelling 164 (primary base paper)","Deming & Noray (2020), Quarterly Journal of Economics 135(4)","Colombo & Marcato (2023), Int. Journal of Manpower 44(9)","Kathuria & Dev (2024), Indian Journal of Labour Economics 67(3) (secondary base paper)","Autor, Levy & Murnane (2003), QJE 118(4)","Henderson & Clark (1990), Administrative Science Quarterly 35(1)","Tushman & Anderson (1986), ASQ 31(3); Dewar & Dutton (1986), Management Science 32(11); Ettlie, Bridges & O'Keefe (1984), Management Science 30(6)","Code and results: GitHub repository (link in report)"],sz=17)
pr.save('report/MTP_Phase2_Slides.pptx')
