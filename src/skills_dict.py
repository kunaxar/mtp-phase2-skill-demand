"""Starter skill dictionary (v0). Categories follow Phase 1 Section 4.4. Not a validated taxonomy."""
SK={
# digital/IT tools
'python':(r'\bpython\b','data/AI'),'sql':(r'\bsql\b|mysql|postgres','data/AI'),'java':(r'\bjava\b(?!\s?script)','IT'),'javascript/react':(r'javascript|\breact(\.?js)?\b|node\.?js|angular','IT'),
'mobile app dev':(r'android|\bios\b|flutter|swift\b|mobile app','IT'),'excel/spreadsheets':(r'\bexcel\b|spreadsheet|vlookup|pivot','digital tools'),
'power bi/tableau':(r'power ?bi|tableau|looker|qlik','data/AI'),
# ERP and finance technology
'sap/erp':(r'\bsap\b|\berp\b|oracle fusion|dynamics 365','ERP/fintech'),'tally/gst':(r'\btally\b|\bgst\b','ERP/fintech'),'payments/upi/fintech':(r'\bupi\b|payment gateway|fintech|digital payment|mobile banking|wallet','ERP/fintech'),
# cloud
'cloud (aws/azure/gcp)':(r'\baws\b|\bazure\b|\bgcp\b|google cloud|cloud computing|cloud','cloud'),'devops/docker/k8s':(r'devops|docker|kubernetes|\bci/cd\b|jenkins|terraform','cloud'),
# data, analytics, AI
'data analytics':(r'data analy|analytics|business intelligence|data visuali|\bmis\b','data/AI'),'machine learning':(r'machine learning|deep learning|\bnlp\b|computer vision|tensorflow|pytorch|scikit','data/AI'),
'big data':(r'hadoop|\bspark\b|big data|kafka|databricks|snowflake','data/AI'),
# GenAI
'generative AI/LLM':(r'generative ai|gen ?ai|\bllms?\b|large language model|chatgpt|openai|gpt-?\d|copilot|prompt engineering|langchain|rag\b','GenAI'),
# digital marketing
'digital marketing/seo':(r'digital marketing|\bseo\b|\bsem\b|google ads|social media marketing|performance marketing|growth marketing|google analytics','digital marketing'),'e-commerce':(r'e-?commerce|marketplace|amazon seller|shopify','digital marketing'),
# collaboration tools
'collaboration tools':(r'\bjira\b|confluence|slack|ms teams|microsoft teams|\bzoom\b|trello|asana|google workspace|office 365','collaboration'),
'crm/salesforce':(r'\bcrm\b|salesforce|hubspot|zoho','digital tools'),
# non-technical
'communication':(r'communication skill|communicat','non-technical'),'leadership/team mgmt':(r'leadership|team management|people management|stakeholder','non-technical'),'project/product mgmt':(r'project management|product management|\bagile\b|\bscrum\b|\bpmp\b','non-technical'),
}
