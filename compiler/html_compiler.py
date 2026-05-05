import re

def compile_html(code, target):
    # This finds everything between > and <
    raw_text = re.findall(r'>([^<]+)<', code)
    
    # NEW STEP: Clean the text! 
    # 1. .strip() removes the "Enter" keys and extra spaces
    # 2. 'if t.strip()' ensures we only keep lines that actually have words
    clean_text = [t.strip() for t in raw_text if t.strip()]

    if target == "Python":
        # Returns a clean list of print statements
        return "\n".join([f'print("{t}")' for t in clean_text])

    elif target == "C":
        # Returns clean C code
        return "\n".join([f'printf("{t}\\n");' for t in clean_text])
    
    return ""