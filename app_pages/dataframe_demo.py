import streamlit as st
import pandas as pd
import altair as alt
from urllib.error import URLError

st.title("📊 DataFrame Demo")

st.write("""
This demo illustrates how Pandas DataFrames and Altair
can be used to explore and visualize agricultural
production data across different countries.
""")

st.markdown("Data source: [UN Data Explorer](https://data.un.org/)")

@st.cache_data
def get_UN_data():
    url = (
        "https://streamlit-demo-data.s3-us-west-2.amazonaws.com/"
        "agri.csv.gz"
    )
    df = pd.read_csv(url)
    return df.set_index("Region")

try:
    df = get_UN_data()

    countries = st.multiselect(
        "Choose countries",
        list(df.index),
        ["China", "United States of America"]
    )

    if not countries:
        st.error("Please select at least one country.")

    else:
        data = df.loc[countries].copy()

        data = data / 1000000.0

        st.subheader("Gross Agricultural Production ($B)")

        st.dataframe(data.sort_index())

        data = data.T.reset_index()

        data = pd.melt(
            data,
            id_vars=["index"]
        ).rename(
            columns={
                "index": "Year",
                "value": "Gross Agricultural Product ($B)"
            }
        )

        chart = (
            alt.Chart(data)
            .mark_area(opacity=0.3)
            .encode(
                x="Year:T",
                y=alt.Y(
                    "Gross Agricultural Product ($B):Q",
                    stack=None
                ),
                color="Region:N"
            )
            .interactive()
        )

        st.altair_chart(chart, width="stretch")

except URLError as e:
    st.error(
        f"This demo requires internet access. "
        f"Connection error: {e.reason}"
    )