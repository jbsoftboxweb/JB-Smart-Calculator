
import streamlit as st
from calculator_core import calculate, format_result

st.set_page_config(
    page_title="JB Smart Calculator",
    page_icon="🧮",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #101827;
    color: white;
}

.main .block-container {
    max-width: 500px;
    padding-top: 2rem;
}

h1, h2, h3, p, label {
    color: white !important;
}

div.stButton > button {
    width: 100%;
    height: 58px;
    border-radius: 12px;
    background: #26364d;
    color: white;
    border: 1px solid #40516a;
    font-size: 20px;
    font-weight: bold;
}

div.stButton > button:hover {
    background: #0284c7;
    color: white;
    border-color: #38bdf8;
}

input {
    background: #1e293b !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h4 style='text-align:center;color:#38BDF8;'>JB SOFTBOX</h4>",
    unsafe_allow_html=True
)

st.title("🧮 JB Smart Calculator")
st.caption("A simple and smart calculator")

if "expression" not in st.session_state:
    st.session_state.expression = ""

if "history" not in st.session_state:
    st.session_state.history = []

def press(value):

    current = st.session_state.expression

    if value == "C":
        st.session_state.expression = ""
        st.session_state.pop("error", None)

    elif value == "DEL":
        st.session_state.expression = current[:-1]

    elif value == "=":

        try:
            result = calculate(current)
            formatted = format_result(result)

            st.session_state.history.append(
                f"{current} = {formatted}"
            )

            st.session_state.expression = formatted
            st.session_state.pop("error", None)

        except Exception as error:
            st.session_state.error = str(error)

    else:
        st.session_state.expression += value
        st.session_state.pop("error", None)


st.text_input(
    "Calculation",
    key="expression",
    placeholder="Enter calculation..."
)

buttons = [
    ["C", "DEL", "(", ")"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "%", "+"],
    ["**", "="]
]

for row_index, row in enumerate(buttons):

    columns = st.columns(len(row))

    for col_index, value in enumerate(row):

        with columns[col_index]:

            st.button(
                value,
                key=f"button_{row_index}_{col_index}",
                on_click=press,
                args=(value,)
            )

if "error" in st.session_state:
    st.error(st.session_state.error)

st.divider()

st.subheader("📜 Calculation History")

if st.session_state.history:

    for item in reversed(st.session_state.history[-10:]):
        st.write("•", item)

    if st.button("Clear History"):
        st.session_state.history = []
        st.rerun()

else:
    st.caption("No calculations yet.")

st.divider()

st.markdown(
    "<p style='text-align:center;color:#94A3B8;'>"
    "© JB Softbox | All rights reserved"
    "</p>",
    unsafe_allow_html=True
)
