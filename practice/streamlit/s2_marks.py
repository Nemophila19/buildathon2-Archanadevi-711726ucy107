"""
🟡 MEDIUM · Exercise S2: Marks table
Task: three number inputs (Maths, Physics, Chemistry).
      Show the AVERAGE with st.metric, and a BAR CHART of the marks.

There is NO solution for this one: you write it. The starter code below already runs.
Do the TODOs one at a time, and save + check the browser after each one.

Run it (terminal in the practice/streamlit folder):
    streamlit run s2_marks.py

Stuck? Ask your AI tutor: "I'm on TODO 2 of practice S2. Give me one hint, not the answer."
"""
import streamlit as st

st.title("📊 Marks Table")

col1, col2, col3 = st.columns(3)
maths = col1.number_input("Maths", min_value=0, max_value=100, value=80)
# TODO 1: two more inputs
physics = col2.number_input("Physics", min_value=0, max_value=100, value=75)
chemistry = col3.number_input("Chemistry", min_value=0, max_value=100, value=90)

# TODO 2: Average with st.metric
average = (maths + physics + chemistry) / 3
st.metric("Average Marks", f"{average:.1f} / 100")

# Your turn: Grade
if average >= 90:
    st.success("Grade: A 🌟 Excellent!")
elif average >= 75:
    st.success("Grade: B 👍 Good!")
elif average >= 50:
    st.warning("Grade: C - Keep trying!")
else:
    st.error("Grade: D - Need more practice!")

# TODO 3: Bar chart of marks
st.subheader("Marks Chart")
st.bar_chart(
    {"Marks": [maths, physics, chemistry]},
)
st.write("Maths:", maths, "| Physics:", physics, "| Chemistry:", chemistry)