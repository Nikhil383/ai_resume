def skill_gap_prompt(resume, jd):
    return f"Analyze skill gaps:\nResume:{resume}\nJD:{jd}"

def keyword_prompt(resume, jd):
    return f"Extract keywords:\nResume:{resume}\nJD:{jd}"

def bullet_prompt(resume, jd):
    return f"Rewrite bullets with impact:\nResume:{resume}\nJD:{jd}"

def summary_prompt(resume, jd):
    return f"Write professional summary:\nResume:{resume}\nJD:{jd}"

def ats_prompt(resume, jd):
    return f"Optimize for ATS:\nResume:{resume}\nJD:{jd}"