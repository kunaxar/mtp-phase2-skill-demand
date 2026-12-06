"""Skill dictionary v1: v0 with six regex fixes made after hand validation of 324 sampled matches (Section 6.4 of the report). Categories follow Phase 1 Section 4.4."""
SK={
# digital/IT tools
'python':(r'\bpython\b','data/AI'),'sql':(r'\bsql\b|mysql|postgres','data/AI'),'java':(r'\bjava\b(?!\s?script)','IT'),'javascript/react':(r'javascript|\breact(\.?js)?\b|node\.?js|angular','IT'),
'mobile app dev':(r'android|\bios\b|flutter|swift\b|mobile app','IT'),'excel/spreadsheets':(r'\bexcel\b(?! (in|at|as|and grow))|spreadsheet|vlookup|pivot','digital tools'),
'power bi/tableau':(r'power ?bi|tableau|looker|qlik','data/AI'),
# ERP and finance technology
'sap/erp':(r'\bsap\b|\berp\b|oracle fusion|dynamics 365','ERP/fintech'),'tally/gst':(r'\btally\b|\bgst\b','ERP/fintech'),'payments/upi/fintech':(r'\bupi\b|payment gateway|\bfintech\b|digital payment|mobile banking|(digital|mobile|e-?) ?wallet','ERP/fintech'),
# cloud
'cloud (aws/azure/gcp)':(r'\baws\b|\bazure\b|\bgcp\b|google cloud|cloud computing|(?<!spring )\bcloud\b','cloud'),'devops/docker/k8s':(r'devops|docker|kubernetes|\bci/cd\b|jenkins|terraform','cloud'),
# data, analytics, AI
'data analytics':(r'data analy|analytics|business intelligence|data visuali','data/AI'),'machine learning':(r'machine learning|deep learning|\bnlp\b|computer vision|tensorflow|pytorch|scikit','data/AI'),
'big data':(r'hadoop|\bspark\b|big data|kafka|databricks|snowflake','data/AI'),
# GenAI
'generative AI/LLM':(r'generative ai|gen ?ai|(?<!llb/)(?<!llb )(?<!llb, )\bllms?\b(?! (from|degree|in law|qualif))|large language model|chatgpt|openai|gpt-?\d|copilot|prompt engineering|langchain|\brag\b','GenAI'),
# digital marketing
'digital marketing/seo':(r'digital marketing|\bseo\b|\bsem\b|google ads|social media marketing|performance marketing|growth marketing|google analytics','digital marketing'),'e-commerce':(r'e-?commerce|online marketplace|amazon seller|shopify|marketplace (seller|manager|listing)','digital marketing'),
# collaboration tools
'collaboration tools':(r'\bjira\b|confluence|slack|ms teams|microsoft teams|\bzoom (meeting|call|video)|trello|asana|google workspace|office 365','collaboration'),
'crm/salesforce':(r'\bcrm\b|salesforce|hubspot|zoho','digital tools'),
# non-technical
'communication':(r'communication skill|communicat','non-technical'),'leadership/team mgmt':(r'leadership|team management|people management|stakeholder','non-technical'),'project/product mgmt':(r'project management|product management|\bagile\b|\bscrum\b|\bpmp\b','non-technical'),
}
