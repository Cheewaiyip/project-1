import streamlit as st


st.set_page_config(page_title="Unit Converter", page_icon="📏")

st.title("📏 Unit Converter")
st.write("Convert between kilometers and miles.")

value = st.number_input(
    "Enter a number:",
    min_value=0.0,
    value=0.0,
    step=1.0,
)

conversion = st.selectbox(
    "Choose a conversion:",
    ("Kilometers → Miles", "Miles → Kilometers"),
)

if st.button("Convert"):
    if conversion == "Kilometers → Miles":
        result = value * 0.621371
        st.success(f"{value:.2f} km = {result:.2f} miles")
    else:
        result = value / 0.621371
        st.success(f"{value:.2f} miles = {result:.2f} km")
