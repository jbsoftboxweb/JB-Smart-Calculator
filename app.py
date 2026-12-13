
import streamlit as st
from calculator_core import calculate, format_result

# ==========================================
# JB SOFTBOX | CYBER CALCULATOR
# ==========================================

st.set_page_config(
    page_title="JB CYBER CALC | JB Softbox",
    page_icon="🧮",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================
# SESSION STATE
# ==========================================

if "expression" not in st.session_state:
    st.session_state.expression = ""

if "history" not in st.session_state:
    st.session_state.history = []

if "error" not in st.session_state:
    st.session_state.error = ""

# ==========================================
# CYBER DESIGN
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(ellipse at 15% 15%,
        rgba(0, 225, 255, 0.12), transparent 40%),
        radial-gradient(ellipse at 85% 80%,
        rgba(125, 50, 255, 0.13), transparent 40%),
        #070b16;
    color: #ffffff;
}

/* Main width */
.stMainBlockContainer {
    max-width: 470px !important;
    padding: 2rem 1rem 2rem !important;
}

/* Hide Streamlit branding */
#MainMenu, footer, header {
    visibility: hidden;
}

/* Brand */
.cyber-brand {
    text-align: center;
    color: #00e5ff;
    font-size: 13px;
    font-weight: 900;
    letter-spacing: 6px;
    margin-top: 8px;
    text-shadow: 0 0 15px rgba(0,229,255,.8);
}

/* Status */
.cyber-status {
    text-align: center;
    color: #65fbd2;
    font-size: 10px;
    letter-spacing: 3px;
    margin: 12px 0 20px;
}

.status-dot {
    color: #00ffae;
    text-shadow: 0 0 12px #00ffae;
}

/* Title */
h1 {
    text-align: center;
    color: #f4fbff !important;
    font-size: 29px !important;
    font-weight: 900 !important;
    letter-spacing: 1px;
    margin-bottom: 5px !important;
    text-shadow: 0 0 18px rgba(0,229,255,.2);
}

/* Subtitle */
.cyber-subtitle {
    text-align: center;
    color: #8395b5;
    font-size: 12px;
    letter-spacing: 1px;
    margin-bottom: 28px;
}

/* Calculator display label */
div[data-testid="stTextInput"] label {
    color: #00dfff !important;
    font-size: 10px !important;
    font-weight: 800 !important;
    letter-spacing: 3px;
}

/* Calculator display */
div[data-testid="stTextInput"] input {
    background: rgba(12, 24, 43, 0.95) !important;
    color: #00f0ff !important;
    border: 1px solid #087f9c !important;
    border-radius: 15px !important;
    height: 75px !important;
    font-size: 29px !important;
    font-weight: 700 !important;
    text-align: right !important;
    box-shadow:
        0 0 12px rgba(0,229,255,.10),
        inset 0 0 18px rgba(0,229,255,.04);
    caret-color: #00e5ff;
}

div[data-testid="stTextInput"] input:focus {
    border-color: #00e5ff !important;
    box-shadow: 0 0 18px rgba(0,229,255,.3) !important;
}

/* Button grid */
div[data-testid="stHorizontalBlock"] {
    gap: 9px !important;
}

/* Standard buttons */
div[data-testid="stButton"] > button {
    width: 100%;
    min-height: 62px;
    border-radius: 15px;
    background: linear-gradient(145deg, #14233c, #101a2e);
    color: #d9f5ff;
    border: 1px solid #273e60;
    font-size: 19px;
    font-weight: 700;
    box-shadow: 0 5px 12px rgba(0,0,0,.25);
    transition: all .2s ease;
}

/* Hover effect */
div[data-testid="stButton"] > button:hover {
    background: #123b55;
    color: #00f0ff;
    border-color: #00e5ff;
    box-shadow:
        0 0 10px rgba(0,229,255,.35),
        0 0 22px rgba(0,229,255,.12);
    transform: translateY(-2px);
}

/* Press effect */
div[data-testid="stButton"] > button:active {
    transform: scale(.96);
}

/* Primary buttons: operators and equals */
div[data-testid="stButton"] > button[kind="primary"] {
    background: linear-gradient(135deg, #007caa, #174acb);
    color: white;
    border: 1px solid #00dfff;
    box-shadow: 0 0 12px rgba(0,190,255,.22);
}

div[data-testid="stButton"] > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #00a9d5, #5655ed);
    color: white;
    box-shadow: 0 0 22px rgba(0,229,255,.5);
}

/* Clear and delete buttons */
div[data-testid="stButton"] > button[kind="secondary"] {
    border-color: #34466b;
}

/* Error message */
div[data-testid="stAlert"] {
    border-radius: 12px;
    border: 1px solid #ff537b;
}

/* History */
.history-item {
    background: rgba(14, 31, 52, .9);
    border: 1px solid #254b69;
    border-left: 3px solid #00dfff;
    border-radius: 9px;
    padding: 12px;
    margin-bottom: 9px;
    color: #c5efff;
    font-size: 13px;
}

/* Expander */
div[data-testid="stExpander"] {
    border: 1px solid #253e60;
    border-radius: 14px;
    background: rgba(12, 25, 44, .7);
}

/* Divider */
hr {
    border-color: #243751 !important;
}

/* Footer */
.cyber-footer {
    text-align: center;
    color: #61738f;
    font-size: 11px;
    letter-spacing: 1px;
    margin-top: 28px;
    padding-top: 18px;
    border-top: 1px solid #243751;
}

.cyber-footer span {
    color: #00dfff;
}

/* Mobile responsive */
@media (max-width: 480px) {

    .stMainBlockContainer {
        padding: 1rem .7rem !important;
    }

    h1 {
        font-size: 24px !important;
    }

    div[data-testid="stButton"] > button {
        min-height: 55px;
        font-size: 16px;
        border-radius: 12px;
    }

    div[data-testid="stTextInput"] input {
        height: 65px !important;
        font-size: 24px !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="cyber-brand">JB SOFTBOX</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="cyber-status">'
    '<span class="status-dot">●</span> SYSTEM ONLINE'
    '</div>',
    unsafe_allow_html=True
)

st.title("⚡ JB CYBER CALC")

st.markdown(
    '<div class="cyber-subtitle">'
    'NEXT GENERATION CALCULATION EXPERIENCE'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# CALCULATION FUNCTION
# ==========================================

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


# ==========================================
# DISPLAY
# ==========================================

st.text_input(
    "SYSTEM DISPLAY",
    key="expression",
    placeholder="0",
    label_visibility="visible"
)

if st.session_state.error:
    st.error("⚠️ " + st.session_state.error)


# ==========================================
# BUTTON GRID
# ==========================================

buttons = [
    [("AC", "C", "secondary"),
     ("DEL", "DEL", "secondary"),
     ("(", "(", "secondary"),
     (")", ")", "secondary")],

    [("7", "7", "secondary"),
     ("8", "8", "secondary"),
     ("9", "9", "secondary"),
     ("÷", "/", "primary")],

    [("4", "4", "secondary"),
     ("5", "5", "secondary"),
     ("6", "6", "secondary"),
     ("×", "*", "primary")],

    [("1", "1", "secondary"),
     ("2", "2", "secondary"),
     ("3", "3", "secondary"),
     ("−", "-", "primary")],

    [("0", "0", "secondary"),
     (".", ".", "secondary"),
     ("%", "%", "primary"),
     ("+", "+", "primary")]
]

for row_index, row in enumerate(buttons):

    columns = st.columns(4, gap="small")

    for col_index, (label, value, style) in enumerate(row):

        with columns[col_index]:

            st.button(
                label,
                key=f"key_{row_index}_{col_index}",
                type=style,
                use_container_width=True,
                on_click=press,
                args=(value,)
            )


# ==========================================
# POWER AND EQUALS
# ==========================================

left, right = st.columns(2, gap="small")

with left:

    st.button(
        "xʸ  POWER",
        key="power",
        type="secondary",
        use_container_width=True,
        on_click=press,
        args=("**",)
    )

with right:

    st.button(
        "⚡ EXECUTE",
        key="execute",
        type="primary",
        use_container_width=True,
        on_click=press,
        args=("=",)
    )


# ==========================================
# CALCULATION HISTORY
# ==========================================

st.markdown("---")

with st.expander("▤  CALCULATION HISTORY"):

    if st.session_state.history:

        for item in reversed(st.session_state.history[-10:]):

            st.markdown(
                f'<div class="history-item">{item}</div>',
                unsafe_allow_html=True
            )

        if st.button("CLEAR HISTORY", key="clear_history"):

            st.session_state.history = []
            st.rerun()

    else:

        st.caption("No calculations recorded yet.")


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div class="cyber-footer">
        POWERED BY <span>JB SOFTBOX</span><br><br>
        © 2026 JB SOFTBOX | ALL RIGHTS RESERVED
    </div>
    """,
    unsafe_allow_html=True
)
