import streamlit as st
import time
import numpy as np

st.title("📈 Plotting Demo")

st.write("""
This demo illustrates a combination of plotting and
animation using Streamlit. Random numbers are generated
continuously to create an animated line chart.
""")

progress_bar = st.sidebar.progress(0)
status_text = st.sidebar.empty()

data = np.random.randn(1, 1)

chart = st.empty()
chart.line_chart(data)

for i in range(1, 101):

    new_rows = data[-1, :] + np.random.randn(5, 1).cumsum(axis=0)

    data = np.concatenate([data, new_rows])

    status_text.text(f"{i}% Complete")

    chart.line_chart(data)

    progress_bar.progress(i)

    time.sleep(0.05)

progress_bar.empty()

st.button("Re-run")