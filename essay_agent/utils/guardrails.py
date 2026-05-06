import re

def detect_ai_cliches(text: str):
    """Flags high-frequency LLM clichés that admissions officers recognize."""
    cliches = [
        r"\bdelve into\b", r"\bat its core\b", r"\btapestry of\b", 
        r"\btestament to\b", r"\bin conclusion\b", r"\bsince the dawn of time\b"
    ]
    
    found = []
    for pattern in cliches:
        if re.search(pattern, text, re.IGNORECASE):
            found.append(f"Cliché detected: '{pattern}'")
    return found
