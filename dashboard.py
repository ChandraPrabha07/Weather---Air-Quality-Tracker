import streamlit as st
import pandas as pd

st.title("My Daily Expense Tracker")
st.header("Weekly Summary")
st.write("Welcome! Here is a breakdown of what I spent this week.")

st.metric(label="Total Savings", value="Rs.1,250")

# Interactive table
expenses = pd.DataFrame({
    "Item": ["Coffee", "Groceries", "Internet Bill"],
    "Cost (Rs.)": [5, 65, 50]
})
st.dataframe(expenses)

