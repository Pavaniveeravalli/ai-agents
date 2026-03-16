TRUST_PROMPT = """
You are a Trust & Verification Agent.
Evaluate the credibility of this statement: {text}
Return JSON with fields: credibility_score, reason, confidence_level.
"""