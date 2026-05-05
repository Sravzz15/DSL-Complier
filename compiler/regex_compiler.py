def compile_regex(code, target):
    lines = [line.strip() for line in code.split('\n') if line.strip()]
    output = []
    
    patterns = {
        "email": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        "digits": r"\d+",
        "words": r"[a-zA-Z]+"
    }

    if target == "Python" and lines:
        output.append("import re")

    for line in lines:
        line_lower = line.lower()
        found_pattern = None
        
        for key, regex in patterns.items():
            if key in line_lower:
                found_pattern = regex
                break
        
        final_regex = found_pattern if found_pattern else line
        
        if target == "Python":
            output.append(f"pattern = re.compile(r'{final_regex}')")
        elif target == "C":
            output.append(f'char *pattern = "{final_regex}";')

    return "\n".join(output)