import streamlit as st
import pandas as pd

st.title("🧪 Streamlit Test")
st.write("If you can see this, Streamlit is working!")

# Simple data test
data = {"Name": ["Alice", "Bob", "Charlie"], "Age": [25, 30, 35]}
df = pd.DataFrame(data)
st.dataframe(df)