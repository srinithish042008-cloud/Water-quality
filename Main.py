import streamlit as st

st.sidebar.title("Virtual Lab Sections")
section = st.sidebar.radio("Go to", ["Aim & Theory", "Experiment", "Quiz", "Feedback"])

# ---------------- AIM & THEORY ----------------
if section == "Aim & Theory":
    st.title("Aim & Theory")

    st.header("Aim")
    st.write("""
    To analyze and evaluate the quality of water using parameters like pH, TDS,
    turbidity, and temperature.
    """)

    st.header("Theory")
    st.write("""
    Water quality is determined by various physical and chemical parameters:

    - **pH**: Indicates acidity or alkalinity (7 = neutral)
    - **TDS (Total Dissolved Solids)**: Amount of dissolved substances
    - **Turbidity**: Clarity of water
    - **Temperature**: Affects chemical reactions and aquatic life

    Safe drinking water must meet standard limits for all these parameters.
    """)

# ---------------- EXPERIMENT ----------------
elif section == "Experiment":
    st.title("Water Quality Testing Experiment")

    st.header("Objective")
    st.write("To determine whether a given water sample is safe for drinking.")

    st.header("Apparatus / Parameters Used")
    st.write("""
    - pH meter
    - TDS meter
    - Turbidity meter
    - Thermometer
    """)

    st.header("Procedure")
    st.write("""
    1. Collect the water sample.
    2. Measure the **pH value** using a pH meter.
       - Ideal range: 6.5 – 8.5

    3. Measure **TDS (mg/L)** using a TDS meter.
       - Acceptable: < 500 mg/L

    4. Measure **turbidity (NTU)**.
       - Safe level: < 5 NTU

    5. Measure **temperature (°C)**.
       - Usually between 20–30°C

    6. Compare all values with standard limits.
    """)

    st.header("Observation")
    st.write("""
    Record the values of pH, TDS, turbidity, and temperature.
    """)

    st.header("Result")
    st.write("""
    If all parameters are within safe limits, water is **safe for drinking**.
    Otherwise, it is **unsafe**.
    """)

# ---------------- QUIZ ----------------
elif section == "Quiz":
    st.title("Water Quality Quiz")

    score = 0

    q1 = st.radio("1. What is the neutral pH value?",
                  ["5", "7", "9"])
    if q1 == "7":
        score += 1

    q2 = st.radio("2. What does TDS measure?",
                  ["Temperature", "Dissolved solids", "Color"])
    if q2 == "Dissolved solids":
        score += 1

    q3 = st.radio("3. Acceptable turbidity level is?",
                  ["< 5 NTU", "> 10 NTU", "50 NTU"])
    if q3 == "< 5 NTU":
        score += 1

    q4 = st.radio("4. High TDS indicates?",
                  ["Pure water", "Contamination", "Neutral water"])
    if q4 == "Contamination":
        score += 1

    q5 = st.radio("5. Ideal drinking water pH range is?",
                  ["2–4", "6.5–8.5", "9–12"])
    if q5 == "6.5–8.5":
        score += 1

    if st.button("Submit Quiz"):
        st.success(f"Your Score: {score}/5")

# ---------------- FEEDBACK ----------------
elif section == "Feedback":
    st.title("Feedback Form")

    name = st.text_input("Enter your name")
    rating = st.slider("Rate this lab", 1, 5)
    comments = st.text_area("Your comments")

    if st.button("Submit Feedback"):
        st.success("Thank you for your feedback!")
