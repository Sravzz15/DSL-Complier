
import streamlit as st

from compiler.sql_compiler import compile_sql
from compiler.html_compiler import compile_html
from compiler.css_compiler import compile_css
from compiler.matlab_compiler import compile_matlab
from compiler.regex_compiler import compile_regex

st.title("Multi-DSL → Python / C Compiler")

dsl = st.selectbox(
    "Select DSL Domain",
    ["SQL", "HTML", "CSS", "MATLAB", "REGEX"]
)

target = st.selectbox(
    "Select Target Language",
    ["Python", "C"]
)

code = st.text_area("Enter DSL Code")

if st.button("Compile"):
    if not code.strip():
        st.warning("Please enter some code first!")
    else:
        try:
            if dsl == "SQL":
                output = compile_sql(code, target)
            elif dsl == "HTML":
                output = compile_html(code, target)
            elif dsl == "CSS":
                output = compile_css(code, target)
            elif dsl == "MATLAB":
                output = compile_matlab(code, target)
            else:
                output = compile_regex(code, target)

            st.subheader("Generated Code")
            # Using .strip() here removes any accidental leading/trailing blank lines
            st.code(output.strip())

        except Exception as e:
            st.error(f"Compilation Error: {str(e)}")