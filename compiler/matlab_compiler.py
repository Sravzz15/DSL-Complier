import re

def compile_matlab(code, target):
    # Split the input into separate lines
    lines = code.split('\n')
    translated_lines = []

    for line in lines:
        line = line.strip() # Remove extra spaces
        if not line: continue # Skip empty lines

        # 1. Handle 'disp' commands
        if "disp(" in line:
            # This extracts what is inside the ( )
            msg = line.split("disp(")[1].split(")")[0]
            
            if target == "Python":
                translated_lines.append(f"print({msg})")
            elif target == "C":
                # In C, we assume it's a string; we add \n for a new line
                translated_lines.append(f'printf("%s\\n", {msg});')

        # 2. Handle simple math/variables like 'x = 5;'
        elif "=" in line:
            clean_val = line.replace(";", "") # Python doesn't need ;
            if target == "Python":
                translated_lines.append(clean_val)
            elif target == "C":
                translated_lines.append(f"{clean_val};")

    # Join all translated lines back together with newlines
    if not translated_lines:
        return "/* No MATLAB code detected or unsupported syntax */"
        
    return "\n".join(translated_lines)