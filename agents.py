def email_parsing_agent(state):
    state.parsed_email = state.raw_email.strip()
    return state
 
 
def intent_classifier_agent(state):
    email = state.parsed_email.lower()
 
    if "invoice" in email or "payment" in email:
        state.intent = "CI"
    else:
        state.intent = "DR"
 
    return state
 
 
# ---- CI WORKFLOW ----
 
def ci_agent(state):
    state.result = "CI Agent: Validating invoice data"
    return state
 
 
def discrepancy_agent(state):
    state.result += " → Discrepancy Agent: No mismatch found"
    return state
 
 
# ---- DR WORKFLOW ----
 
def dr_agent(state):
    state.result = "DR Agent: Handling dispute resolution"
    return state