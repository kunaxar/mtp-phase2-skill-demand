"""Skill dictionary v1 = v0 (23 groups, unchanged) plus 4 groups for terms named in Phase 1 (remote work, cybersecurity, 5G/IoT, RPA/automation)."""
from skills_dict import SK as V0
NEW={'remote/hybrid work':(r'work from home|\bwfh\b|remote work|work remotely|hybrid (work|model)|fully remote|remote position|remote job','collaboration'),
'cybersecurity':(r'cyber ?security|information security|infosec|network security|\bsiem\b|penetration test|\bsoc analyst|vulnerabilit','IT'),
'5G/IoT/telecom tech':(r'\b5g\b|\biot\b|internet of things|\blte\b|telecom (network|engineer)|embedded system','IT'),
'RPA/automation':(r'\brpa\b|robotic process|ui ?path|automation anywhere|blue prism|process automation|test automation|selenium','data/AI')}
SK1={**V0,**NEW}
