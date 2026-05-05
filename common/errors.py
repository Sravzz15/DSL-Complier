class DSLSyntaxError(Exception):
    """Raised when DSL syntax is invalid"""
    pass

class DSLCompileError(Exception):
    """Raised when compilation fails"""
    pass

def handle_error(e):
    """Converts an error into a string for the UI"""
    return f"Compilation Failed: {str(e)}"
