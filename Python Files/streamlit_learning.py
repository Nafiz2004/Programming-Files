

import streamlit as st
import pandas as pd

st.write("Hello nice")
st.text_input("what is yout name?")

uploaded_file = st.file_uploader("Upload a CSV or Excel file", type = ["csv", "xlsx"])

dataset = pd.read_csv()
data.write(dataset)
