import streamlit as st
#title
st.title("🦾BMI Calculator")

#discription
st.write("enter your weight and height to calculate your BMI")
#input
weight = st.number_input("Enter your weight in kg", min_value=0.0, step=1.0)
height = st.number_input("Enter your height in m", min_value=0.0, step=1.0)

#button
if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)
        
        st.success(f"BMI calculated successfully! Your BMI is: {bmi:.2f}")
        
        #categorize BMI
        if bmi < 18.5:
            st.warning("You are underweight.")
        elif bmi < 25:
            st.info("You have a normal weight.")
        else:
            st.error("You are overweight.")

    else:
        st.error("please enter a valid height greater than 0")