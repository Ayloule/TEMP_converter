import streamlit as st

st.title("EXERCICE 2")
st.header("Temperature Converter")

#1.Allow the user to select the type of conversion: Celsius to Fahrenheit or Fahrenheit to Celsius.
conversion = st.radio("Select conversion:", ("Celsius to Fahrenheit", "Fahrenheit to Celsius"))

#2.Based on the selected option, show the appropriate input field for the temperature.
if conversion == "Celsius to Fahrenheit":
    temp_c = st.number_input("Enter temperature in Celsius:", step=1) # Two number after the decimal point
    if st.button("Convert"):
        temp_f = (temp_c * 9/5) + 32
        #3.Display the converted temperature with a clear and formatted result.
        st.success(f"{temp_c:.2f} °C = {temp_f:.2f} °F")

elif conversion == "Fahrenheit to Celsius":
    temp_f = st.number_input("Enter temperature in Fahrenheit:", step=1)
    if st.button("Convert"):
        temp_c = (temp_f - 32) * 5/9
        st.success(f"{temp_f:.2f} °F = {temp_c:.2f} °C")
