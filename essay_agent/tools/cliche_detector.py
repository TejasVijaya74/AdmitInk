import re

def detect_cliches(text: str):
    # Common "AI-isms" and overused admissions phrases
    patterns = [
        (r"delve into", "AI cliché"),
        (r"tapestry of", "Overused metaphor"),
        (r"since the dawn of time", "Admissions red flag"),
        (r"passion for helping others", "Generic statement"),
        (r"at its core", "Filler phrase")
    ]
    
    findings = []
    for pattern, label in patterns:
        if re.search(pattern, text, re.IGNORECASE):
            findings.append(f"{label}: '{pattern}'")
    
    return findings
