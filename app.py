import streamlit as st

# --- Company Logos ---
col1, col2 = st.columns([1, 1])
with col1:
    st.image("soltherm.png", width=220)
with col2:
    st.image("bolix.png", width=220)

# --- Title ---
st.title("Kalkulator Dachu Chłodnego — przyjazny dla klienta (PL)")

st.write("Tutaj będzie pełna logika kalkulatora, z wynikami, wykresami i porównaniami.")
