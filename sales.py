import streamlit as st
import pandas as pd

# Line chart for growth over time
study_hours = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu"],
    "Hours": [2, 3.5, 1.5, 4]
}).set_index("Day")

st.line_chart(study_hours)

# Bar chart for comparing items
fruit_sales = pd.DataFrame({
    "Fruit": ["Apples", "Bananas", "Oranges"],
    "Sold": [40, 25, 30]
}).set_index("Fruit")

st.bar_chart(fruit_sales)


# Dropdown menu in the main area
favorite_color = st.selectbox("Pick a color:", ["Red", "Blue", "Green"])
st.write("You selected:", favorite_color)

# Slider placed inside the left sidebar
age = st.sidebar.slider("Select your age:", min_value=10, max_value=80, value=25)
st.sidebar.write("Selected age:", age)
