import streamlit as st
from pages import home, teams, players, schedule, stories

st.set_page_config(layout="wide")

if "page" not in st.session_state:
    st.session_state["page"] = "Home"

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Teams", "Players", "Schedule", "Stories"]
)

st.session_state["page"] = page

if page == "Home":
    home.render()
elif page == "Teams":
    teams.render()
elif page == "Players":
    players.render()
elif page == "Schedule":
    schedule.render()
elif page == "Stories":
    stories.render()