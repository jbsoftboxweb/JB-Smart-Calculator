
import streamlit as st
from calculator_core import calculate, format_result

# --------------------------------
# PAGE SETTINGS
# --------------------------------

st.set_page_config(
    page_title="JB Smart Calculator",
    page_icon="🧮",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --------------------------------
# CUSTOM DESIGN
# --------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #0b1120;
    color: #ffffff;
}

/* Calculator width */
.main .block-container {
    max-width: 460px;
    padding: 2rem 1rem 2rem 1rem;
}

/* Hide unnecessary Streamlit elements */
#MainMenu, footer {
    visibility: hidden;
}

/* Brand */
.brand {
    text-align: center;
    color: #38bdf8;
    font-size: 15px;
    font-weight: 800;
    letter-spacing: 4px;
    margin-bottom: 8px;
}

/* Heading */
h1 {
    text-align: center;
    font-size: 30px !important;
    font-weight: 800 !important;
    color: #ffffff !important;
    margin-bottom: 5px !important;
}

.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 14px;
    margin-bottom: 25px;
}

/* Display */
div[data-testid="stTextInput"] input {
    background: #17243a !important;
    color: #ffffff !important;
    border: 1px solid #334968 !important;
    border-radius: 15px !important;
    height: 65px;
    font-size: 25px !important;
    text-align: right;
    font-weight: 600;
}

div[data-testid="stTextInput"] label {
    color: #94a3b8 !important;
}

/* All calculator buttons */
div[data-testid="stButton"] > button {
    width: 100%;
    min-height: 62px;
    border-radius: 13px;
    background: #1e2d45;
    color: #ffffff;
    border: 1px solid #344966;
    font-size: 19px;
    font-weight: 700;
    transition: all 0.2s ease;
}

/* Hover */
div[data-testid="stButton"] > button:hover {
    background: #2563eb;
    color: #ffffff;
    border-color: #60a5fa;
}

/* Equals button */
div[data-testid="stButton"] > button[kind="primary"] {
    background: #0284c7;
    color: white;
    border: none;
}

div[data-testid="stButton"] > button[kind="primary"]:hover {
    background: #0ea5e9;
}

/* Spacing */
div[data-testid="stHorizontalBlock"] {
    gap: 10px;
}

/* History */
.history-item {
    background: #17243a;
    border: 1px solid #293d5b;
    border-radius: 10px;
    padding: 10px 14px;
    margin-bottom: 8px;
    color: #cbd5e1;
    font-size: 14px;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    margin-top: 30px;
    padding-top: 15px;
    border-top: 1px solid #26364d;
}

/* Mobile */
@media (max-width: 480px) {
    .main .block-container {
        padding: 1.2rem 0.8rem;
    }

    h1 {
        font-size: 25px !important;
    }

    div[data-testid="stButton"] > button {
        min-height: 55px;
        font-size: 17px;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# BRAND AND TITLE
# --------------------------------

st.markdown(
    '<div class="brand">JB SOFTBOX</div>',
    unsafe_allow_html=True
)

st.title("🧮 JB Smart Calculator")

st.markdown(
    '<div class="subtitle">'
    'Simple calculations. Smarter experience.'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------
# SESSION DATA
# --------------------------------

if "expression" not in st.session_state:
    st.session_state.expression = ""

if "history" not in st.session_state:
    st.session_state.history = []

if "error" not in st.session_state:
    st.session_state.error = ""


# --------------------------------
# CALCULATOR FUNCTIONS
# --------------------------------

def press(value):

    current = st.session_state.expression

    if value == "C":
        st.session_state.expression = ""
        st.session_state.error = ""

    elif value == "DEL":
        st.session_state.expression = current[:-1]
        st.session_state.error = ""

    elif value == "=":

        try:
            result = calculate(current)
            formatted = format_result(result)

            st.session_state.history.append(
                f"{current} = {formatted}"
            )

            st.session_state.expression = formatted
            st.session_state.error = ""

        except Exception as error:
            st.session_state.error = str(error)

    else:
        st.session_state.expression += value
        st.session_state.error = ""


# --------------------------------
# DISPLAY
# --------------------------------

st.text_input(
    "CALCULATION",
    key="expression",
    placeholder="0",
    label_visibility="visible"
)

if st.session_state.error:
    st.error(st.session_state.error)


# --------------------------------
# BUTTON LAYOUT
# --------------------------------

buttons = [
    ["C", "DEL", "(", ")"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "%", "+"]
]

for row_index, row in enumerate(buttons):

    columns = st.columns(4, gap="small")

    for col_index, value in enumerate(row):

        with columns[col_index]:

            st.button(
                value,
                key=f"button_{row_index}_{col_index}",
                use_container_width=True,
                on_click=press,
                args=(value,)
            )


# --------------------------------
# POWER AND EQUALS
# --------------------------------

columns = st.columns(2, gap="small")

with columns[0]:

    st.button(
        "xʸ  ( ** )",
        key="power_button",
        use_container_width=True,
        on_click=press,
        args=("**",)
    )

with columns[1]:

    st.button(
        "=  CALCULATE",
        key="equals_button",
        type="primary",
        use_container_width=True,
        on_click=press,
        args=("=",)
    )


# --------------------------------
# HISTORY
# --------------------------------

st.markdown("---")

with st.expander("📜  Calculation History"):

    if st.session_state.history:

        for item in reversed(st.session_state.history[-10:]):

            st.markdown(
                f'<div class="history-item">{item}</div>',
                unsafe_allow_html=True
            )

        if st.button("Clear History", key="clear_history"):
            st.session_state.history = []
            st.rerun()

    else:
        st.caption("Your calculations will appear here.")


# --------------------------------
# FOOTER
# --------------------------------

st.markdown(
    """
    <div class="footer">
        © 2026 JB Softbox<br>
        Made with ❤️ using Python
    </div>
    """,
    unsafe_allow_html=True
)
