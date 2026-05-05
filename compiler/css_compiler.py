import re

def compile_css(code, target):
    # Matches any 'property: value;' pattern
    pairs = re.findall(r'([a-zA-Z\-]+)\s*:\s*([^;]+);', code)
    
    if not pairs:
        return "# No valid CSS rules found"

    output_lines = []
    for prop, value in pairs:
        p, v = prop.strip(), value.strip()
        
        if target == "Python":
            # Output format: print("property: value")
            output_lines.append(f'print("{p}: {v}")')
        elif target == "C":
            output_lines.append(f'printf("%s: %s\\n", "{p}", "{v}");')

    return "\n".join(output_lines)