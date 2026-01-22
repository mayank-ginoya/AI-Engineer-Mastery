# Day 29 Task: The Guardrail

banned_words = ["password", "secret_key", "ssn", "credit_card"]

def apply_guardrail(ai_response):
    words = ai_response.lower().split()
    is_safe = True
    filtered_response = ai_response
    
    for word in banned_words:
        if word in filtered_response.lower():
            is_safe = False
            # Replace the sensitive word with [REDACTED]
            import re
            pattern = re.compile(re.escape(word), re.IGNORECASE)
            filtered_response = pattern.sub("[REDACTED]", filtered_response)
            
    return filtered_response, is_safe

# --- TEST ---
raw_ai_output = "I can help you. Your temporary password is 'p@ss123'. Please let me know if you need anything else."
clean_output, safe_flag = apply_guardrail(raw_ai_output)

print(f"RAW OUTPUT: {raw_ai_output}")
print(f"CLEAN OUTPUT: {clean_output}")
print(f"WAS SAFE? {safe_flag}")
