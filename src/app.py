import streamlit as st
from query_engine import total_crimes, top_crime_types, arrests_by_gender

st.set_page_config(page_title="Crime Analytics Q&A", layout="centered")

st.title("🚨 Crime Analytics Q&A System")
st.write("Built using NCRB datasets from data.gov.in")

option = st.selectbox(
    "Select Query Type:",
    ["Compare Crimes Between States", "Top Crime Types in a State", "Arrests by Gender"]
)

# --- Compare Crimes Between States ---
if option == "Compare Crimes Between States":
    s1 = st.text_input("Enter first state:")
    s2 = st.text_input("Enter second state:")
    if st.button("Compare"):
        if not s1 or not s2:
            st.warning("Please enter both states to compare.")
        else:
            res1, rows1_df = total_crimes(s1)
            res2, rows2_df = total_crimes(s2)

            if rows1_df.empty:
                st.error(f"No data found for state: {s1}")
            else:
                st.success(f"{s1.title()}: {res1} crimes")

            if rows2_df.empty:
                st.error(f"No data found for state: {s2}")
            else:
                st.success(f"{s2.title()}: {res2} crimes")

            rows_used = len(rows1_df) + len(rows2_df)
            st.caption(f"Data Source: clean_crime_by_state_2020.csv | Rows used: {rows_used}")

# --- Top Crime Types in a State ---
elif option == "Top Crime Types in a State":
    state = st.text_input("Enter state:")
    if st.button("Show"):
        if not state:
            st.warning("Please enter a state.")
        else:
            result = top_crime_types(state)
            if result.empty:
                st.error(f"No data found for state: {state}")
            else:
                st.table(result)

# --- Arrests by Gender ---
elif option == "Arrests by Gender":
    state = st.text_input("Enter state:")
    if st.button("Show"):
        if not state:
            st.warning("Please enter a state.")
        else:
            result = arrests_by_gender(state)
            if result.empty:
                st.error(f"No data found for state: {state}")
            else:
                st.table(result)
