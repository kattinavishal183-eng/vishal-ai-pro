import streamlit as st
import sqlite3
import pandas as pd
import joblib

# Load trained model
model = joblib.load("model.pkl")

# Database connection
conn = sqlite3.connect("student.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    hours REAL,
    attendance REAL,
    previous_marks REAL,
    prediction TEXT
)
""")
conn.commit()

st.set_page_config(page_title="AI Student Performance Prediction", page_icon="🎓")

st.title("🎓 AI Student Performance Prediction System")
st.write("Enter Student Details")

name = st.text_input("Student Name")
hours = st.slider("Hours Studied", 0, 12, 5)
attendance = st.slider("Attendance (%)", 0, 100, 75)
previous_marks = st.slider("Previous Marks", 0, 100, 60)

if st.button("Predict Performance"):

    prediction = model.predict([[hours, attendance, previous_marks]])

    if prediction[0] == 1:
        result = "✅ Good Performance"
        st.success(result)
    else:
        result = "❌ Poor Performance"
        st.error(result)

    cursor.execute(
        "INSERT INTO students(name,hours,attendance,previous_marks,prediction) VALUES(?,?,?,?,?)",
        (name, hours, attendance, previous_marks, result)
    )
    conn.commit()

st.subheader("Prediction History")

df = pd.read_sql_query("SELECT * FROM students", conn)
st.dataframe(df)

if not df.empty:
    st.subheader("Attendance Chart")
    st.bar_chart(df["attendance"])

    st.subheader("Previous Marks Chart")
    st.line_chart(df["previous_marks"])