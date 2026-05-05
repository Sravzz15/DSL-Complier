import re

def tokenize(code):
    """
    Splits keywords and symbols, ignoring extra spaces and newlines.
    """
    tokens = re.findall(r'\w+|[^\s\w]', code)
    return [t for t in tokens if t.strip()]

def get_text_between(code, start_tag, end_tag):
    """
    Extracts content inside HTML-style tags.
    """
    pattern = rf'<{start_tag}>(.*?)</{end_tag}>'
    return re.findall(pattern, code, re.DOTALL)