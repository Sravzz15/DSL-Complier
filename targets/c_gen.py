def generate_c(ir):
    """
    Improved C generator that handles dynamic columns and skips empty values.
    """

    if ir["type"] == "print":
        # .strip() prevents generating printf("\n"); for empty lines
        clean_value = ir["value"].strip()
        
        if clean_value:
            return f'printf("{clean_value}\\n");'
        else:
            return ""

    elif ir["type"] == "loop":
        # Extract columns dynamically
        columns = ir.get("columns", [])
        table = ir.get("table", "data")
        
        # Create placeholders like "%s %s" based on number of columns
        placeholders = " ".join(["%s" for _ in columns])
        
        # Create data access like data[i].name, data[i].age
        col_access = ", ".join([f"{table}[i].{c}" for c in columns])
        
        return (
            f"for(int i = 0; i < n; i++) {{\n"
            f'    printf("{placeholders}\\n", {col_access});\n'
            f"}}"
        )

    else:
        raise Exception("Unsupported IR type")