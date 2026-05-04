import streamlit as st

st.title("EXERCICE 2")
st.header("Temperature Converter")

conversion = st.radio("Select conversion:", ("Celsius to Fahrenheit", "Fahrenheit to Celsius"))

if conversion == "Celsius to Fahrenheit":
    temp_c = st.number_input("Enter temperature in Celsius:", step=0.1, format="%.2f")
    if st.button("Convert"):
        temp_f = (temp_c * 9/5) + 32
        st.success(f"{temp_c:.2f} °C = {temp_f:.2f} °F")

elif conversion == "Fahrenheit to Celsius":
    temp_f = st.number_input("Enter temperature in Fahrenheit:", step=0.1, format="%.2f")
    if st.button("Convert"):
        temp_c = (temp_f - 32) * 5/9
        st.success(f"{temp_f:.2f} °F = {temp_c:.2f} °C")
