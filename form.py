import streamlit as st
import pandas as pd
import os

st.title("📋 Student Registration Form")

# Form
with st.form("form1"):
    name = st.text_input("👤 Name")
    email = st.text_input("📧 Email")
    course = st.text_input("📘 Course")
    submit = st.form_submit_button("Submit")

    if submit:
        # Prepare data
        new_data = {"Name": name, "Email": email, "Course": course}

        # Check if file exists
        if os.path.exists("students.csv"):
            df = pd.read_csv("students.csv")
            df = df.append(new_data, ignore_index=True)
        else:
            df = pd.DataFrame([new_data])

        # Save to CSV
        df.to_csv("students.csv", index=False)

        st.success("✅ Form submitted successfully!")
