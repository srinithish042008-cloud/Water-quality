import streamlit as st

# Sidebar
st.sidebar.title("📚 Virtual Lab Sections")
section = st.sidebar.radio(
    "Go to:",
    ["Aim & Theory", "Experiment", "Quiz", "Feedback"]
)

# Main content
if section == "Aim & Theory":
    st.header("Aim & Theory")
    st.write("Explain the aim here...")

elif section == "Experiment":
    st.header("Experiment")

    if st.button("🚀 Run Experiment"):
        st.success("Experiment completed successfully!")

    st.subheader("📊 Calculated Observation Table")
    st.dataframe({
        "Relative Viscosity (ηr)": [2.39, 1.54],
        "Concentration": [1, 1.1],
        "Flow Time": [239, 154]
    })

elif section == "Quiz":
    st.header("Quiz")
    st.write("Add questions here")

elif section == "Feedback":
    st.header("Feedback")
    st.text_area("Your feedback")
