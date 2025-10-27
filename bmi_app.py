import streamlit as st

# App title
st.set_page_config(page_title="BMI Calculator", page_icon="⚖️", layout="centered")

st.title("⚖️ BMI Calculator")
st.write("Calculate your Body Mass Index and understand your health category.")

# --- Input fields ---
st.subheader("Enter your details")

# You can choose units (optional)
unit = st.radio("Select Unit:", ("Metric (kg, m)", "Imperial (lbs, inches)"))

if unit == "Metric (kg, m)":
    weight = st.number_input("Enter your weight (kg):", min_value=0.0, format="%.2f")
    height = st.number_input("Enter your height (m):", min_value=0.0, format="%.2f")
    if height > 0:
        bmi = weight / (height ** 2)
else:
    weight = st.number_input("Enter your weight (lbs):", min_value=0.0, format="%.2f")
    height = st.number_input("Enter your height (inches):", min_value=0.0, format="%.2f")
    if height > 0:
        bmi = 703 * weight / (height ** 2)

# --- Calculate Button ---
if st.button("Calculate BMI"):
    if height <= 0 or weight <= 0:
        st.error("Please enter valid weight and height values.")
    else:
        st.success(f"Your BMI is **{bmi:.2f}**")

        # --- BMI Category ---
        if bmi < 18.5:
            st.info("You are **Underweight** 😟")
        elif 18.5 <= bmi < 24.9:
            st.success("You are **Normal weight** 😃")
        elif 25 <= bmi < 29.9:
            st.warning("You are **Overweight** 😐")
        else:
            st.error("You are **Obese** 😔")

# --- Footer ---
st.markdown("---")
st.caption("Developed with ❤️ using Streamlit")
