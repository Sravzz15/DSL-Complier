def generate_python(ir):
    """
    Improved IR generator that skips empty text and newlines.
    """

    if ir["type"] == "print":
        # .strip() removes "Enter" characters (\n) and extra spaces
        clean_value = ir["value"].strip()
        
        # FIX: Use clean_value inside the f-string
        if clean_value:
            return f'print("{clean_value}")' 
        else:
            return ""

    elif ir["type"] == "loop":
        cols = ", ".join([f'row["{c}"]' for c in ir["columns"]])
        return (
            f'for row in {ir["table"]}:\n'
            f'    print({cols})'
        )

    else:
        raise Exception("Unsupported IR type")