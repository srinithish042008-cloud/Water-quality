import streamlit as st

st.title("Virtual Lab - Water Quality Testing")

st.write("Enter the water sample parameters below")

ph = st.slider("pH Value", 0.0, 14.0, 7.0)
tds = st.number_input("TDS (mg/L)", 0, 2000, 300)
turbidity = st.number_input("Turbidity (NTU)", 0, 100, 5)
temperature = st.number_input("Temperature (°C)", 0, 50, 25)

if st.button("Check Water Quality"):
    if 6.5 <= ph <= 8.5 and tds < 500 and turbidity < 5:
        st.success("Water Quality: SAFE FOR DRINKING")
    elif 6 <= ph <= 9 and tds < 1000:
        st.warning("Water Quality: MODERATELY SAFE")
    else:
        st.error("Water Quality: UNSAFE / POLLUTED")
