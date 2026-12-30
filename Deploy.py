#!/usr/bin/env python
# coding: utf-8

# In[1]:


import streamlit as st
import pandas as pd
import numpy as np

# App title and description
st.title(" Deployed Streamlit Application")
st.write("This app is hosted via GitHub and Streamlit Community Cloud.")

# Sidebar inputs
st.sidebar.header("User Controls")
num_points = st.sidebar.slider("Number of data points", min_value=10, max_value=100, value=50)
chart_type = st.sidebar.selectbox("Select Chart Type", ["Line Chart", "Bar Chart"])

# Generate sample data
data = pd.DataFrame({
    "Step": np.arange(1, num_points + 1),
    "Value": np.random.randn(num_points).cumsum()
})

# Display data and chart
st.subheader("Interactive Visualization")
if chart_type == "Line Chart":
    st.line_chart(data.set_index("Step"))
else:
    st.bar_chart(data.set_index("Step"))

if st.checkbox("Show Raw Data"):
    st.dataframe(data)


# In[7]:


np.random.randn(1,10).cumsum()


# In[ ]:




