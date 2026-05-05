import re

def compile_sql(code, target):
    # Extracts columns, table, and condition
    match = re.search(r"SELECT\s+(.+?)\s+FROM\s+(\w+)(?:\s+WHERE\s+(.+))?", code, re.IGNORECASE)
    
    if not match:
        return "# Invalid SQL syntax"

    cols_str, table, condition = match.groups()
    cols = [c.strip() for c in cols_str.split(",")]

    if target == "Python":
        dict_build = ", ".join([f"'{c}': u['{c}']" for c in cols])
        if condition:
            cond_py = condition.replace("=", "==") # Simple conversion
            return f"result = [{{{dict_build}}} for u in {table} if u['{condition.split()[0]}'] {condition.split()[1]} {condition.split()[2]}]"
        return f"result = [{{{dict_build}}} for u in {table}]"

    elif target == "C":
        printf_cols = ", ".join([f"users[i].{c}" for c in cols])
        placeholders = ", ".join(["%s" if c == "name" else "%d" for c in cols])
        
        c_code = f"for (int i = 0; i < {table}_count; i++) {{\n"
        if condition:
            c_code += f"    if (users[i].{condition}) {{\n"
            c_code += f'        printf("{placeholders}\\n", {printf_cols});\n'
            c_code += "    }\n"
        else:
            c_code += f'    printf("{placeholders}\\n", {printf_cols});\n'
        c_code += "}"
        return c_code