import streamlit as st

_RTL_CSS = """
<style>
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] td,
[data-testid="stMarkdownContainer"] th,
[data-testid="stCaptionContainer"] {
    unicode-bidi: plaintext;
    text-align: start;
}
</style>
"""


def apply_rtl() -> None:
    st.markdown(_RTL_CSS, unsafe_allow_html=True)
