
import streamlit as st
from calculator_core import calculate, format_result

# ==========================================
# JB SOFTBOX | JB CYBER CALC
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
# CYBER THEME
# ==========================================

st.markdown("""
<style>

/* Background */
.stApp {
    background:
        radial-gradient(ellipse at 12% 15%,
        rgba(0, 225, 255, 0.13), transparent 42%),
        radial-gradient(ellipse at 88% 82%,
        rgba(125, 50, 255, 0.15), transparent 42%),
        #070b16;
    color: #ffffff;
}

/* Main container */
.stMainBlockContainer {
    max-width: 470px !important;
    padding: 2rem 1rem 2rem !important;
}

/* Hide Streamlit branding */
#MainMenu, footer, header {
    visibility: hidden;
}

/* Disable text selection */
.stApp, .stApp * {
    -webkit-user-select: none !important;
    user-select: none !important;
    -webkit-user-drag: none;
}

/* Keep display editable */
.stApp input,
.stApp textarea {
    -webkit-user-select: text !important;
    user-select: text !important;
    cursor: text;
}

/* Brand */
.cyber-brand {
    text-align: center;
    color: #00e5ff;
    font-size: 13px;
    font-weight: 900;
    letter-spacing: 6px;
    text-shadow: 0 0 15px rgba(0,229,255,.8);
    margin-top: 8px;
}

/* Online status */
.cyber-status {
    text-align: center;
    color: #65fbd2;
    font-size: 10px;
    letter-spacing: 3px;
    margin: 12px 0 20px;
    text-shadow: 0 0 10px rgba(0,255,174,.5);
}

/* Heading */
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

/* Display label */
div[data-testid="stTextInput"] label {
    color: #00dfff !important;
    font-size: 10px !important;
    font-weight: 800 !important;
    letter-spacing: 3px;
}

/* Display input */
div[data-testid="stTextInput"] input {
    background: rgba(12, 24, 43, 0.96) !important;
    color: #00f0ff !important;
    border: 1px solid #087f9c !important;
    border-radius: 15px !important;
    height: 75px !important;
    font-size: 27px !important;
    font-weight: 700 !important;
    text-align: right !important;
    box-shadow:
        0 0 12px rgba(0,229,255,.12),
        inset 0 0 18px rgba(0,229,255,.04);
    caret-color: #00e5ff;
}

div[data-testid="stTextInput"] input:focus {
    border-color: #00e5ff !important;
    box-shadow: 0 0 18px rgba(0,229,255,.3) !important;
}

/* Button spacing */
div[data-testid="stHorizontalBlock"] {
    gap: 9px !important;
}

/* Calculator buttons */
div[data-testid="stButton"] > button {
    width: 100%;
    min-height: 62px;
    border-radius: 15px;
    background: linear-gradient(145deg, #14233c, #101a2e);
    color: #d9f5ff;
    border: 1px solid #273e60;
    font-size: 18px;
    font-weight: 700;
    box-shadow: 0 5px 12px rgba(0,0,0,.25);
    transition: all .2s ease;
}

/* Hover */
div[data-testid="stButton"] > button:hover {
    background: #123b55;
    color: #00f0ff;
    border-color: #00e5ff;
    box-shadow:
        0 0 10px rgba(0,229,255,.35),
        0 0 22px rgba(0,229,255,.12);
    transform: translateY(-2px);
}

/* Press */
div[data-testid="stButton"] > button:active {
    transform: scale(.96);
}

/* Operator buttons */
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

/* Error */
div[data-testid="stAlert"] {
    border-radius: 12px;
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

/* History expander */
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

/* Mobile */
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
        font-size: 23px !important;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# CALCULATOR ACTIONS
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
            if not current.strip():
                return

            result = calculate(current)
            formatted = format_result(result)

            st.session_state.history.append(
                f"{current} = {formatted}"
            )

            st.session_state.history = (
                st.session_state.history[-50:]
            )

            st.session_state.expression = formatted
            st.session_state.error = ""

        except Exception:
            st.session_state.error = (
                "Invalid calculation. Please check your expression."
            )

    else:
        st.session_state.expression += value
        st.session_state.error = ""


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="cyber-brand">JB SOFTBOX</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="cyber-status">● SYSTEM ONLINE</div>',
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
# CALCULATOR DISPLAY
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
# CALCULATOR KEYPAD
# ==========================================

# Each button has a unique keyboard shortcut.
# Punctuation operators can still be typed
# directly into the display.

buttons = [
    [
        ("AC", "C", "secondary", "Ctrl+Backspace"),
        ("DEL", "DEL", "secondary", "Backspace"),
        ("(", "(", "secondary", None),
        (")", ")", "secondary", None)
    ],
    [
        ("7", "7", "secondary", "7"),
        ("8", "8", "secondary", "8"),
        ("9", "9", "secondary", "9"),
        ("÷", "/", "primary", None)
    ],
    [
        ("4", "4", "secondary", "4"),
        ("5", "5", "secondary", "5"),
        ("6", "6", "secondary", "6"),
        ("×", "*", "primary", None)
    ],
    [
        ("1", "1", "secondary", "1"),
        ("2", "2", "secondary", "2"),
        ("3", "3", "secondary", "3"),
        ("−", "-", "primary", None)
    ],
    [
        ("0", "0", "secondary", "0"),
        (".", ".", "secondary", None),
        ("%", "%", "primary", None),
        ("+", "+", "primary", None)
    ]
]

for row_index, row in enumerate(buttons):

    columns = st.columns(4, gap="small")

    for col_index, (label, value, style, shortcut) in enumerate(row):

        with columns[col_index]:

            button_options = {
                "key": f"key_{row_index}_{col_index}",
                "type": style,
                "use_container_width": True,
                "on_click": press,
                "args": (value,)
            }

            if shortcut:
                button_options["shortcut"] = shortcut

            st.button(label, **button_options)


# ==========================================
# POWER AND EXECUTE
# ==========================================

left, right = st.columns(2, gap="small")

with left:
    st.button(
        "xʸ POWER",
        key="power_button",
        type="secondary",
        use_container_width=True,
        on_click=press,
        args=("**",)
    )

with right:
    st.button(
        "⚡ EXECUTE",
        key="execute_button",
        type="primary",
        use_container_width=True,
        on_click=press,
        args=("=",),
        shortcut="Enter"
    )


# ==========================================
# KEYBOARD HELP
# ==========================================

with st.expander("⌨️ KEYBOARD SHORTCUTS"):

    st.markdown("""
    **Number keys:** 0–9

    **Operators:** Type +, -, *, /, %, and brackets
    directly into the display.

    **Backspace:** Delete last character

    **Ctrl + Backspace:** Clear display

    **Enter:** Calculate

    **Decimal:** Type . directly into the display
    """)


# ==========================================
# CALCULATION HISTORY
# ==========================================

st.markdown("---")

with st.expander("▤ CALCULATION HISTORY"):

    if st.session_state.history:

        for item in reversed(st.session_state.history[-10:]):

            st.markdown(
                f'<div class="history-item">{item}</div>',
                unsafe_allow_html=True
            )

        if st.button(
            "CLEAR HISTORY",
            key="clear_history"
        ):
            st.session_state.history = []
            st.rerun()

    else:
        st.caption("No calculations recorded yet.")


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="cyber-footer">
    POWERED BY <span>JB SOFTBOX</span><br><br>
    © 2026 JB SOFTBOX | ALL RIGHTS RESERVED
</div>
""", unsafe_allow_html=True)
