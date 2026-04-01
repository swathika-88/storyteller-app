import os
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"
import streamlit as st
from core.state_manager import init_session_state
from components.sidebar import render_sidebar
from components.setup_phase import render_setup_phase
from components.story_phase import render_story_phase

# -- Page Configuration --
st.set_page_config(
    page_title="Story Weaver AI",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="expanded"
)

# -- Inject Custom CSS --
try:
    with open("assets/styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

# -- Initialize Core State --
init_session_state()

# -- Main Application Flow --
temperature = render_sidebar()

st.title("✨ AI Story Weaver")

if not st.session_state.is_started:
    render_setup_phase(temperature)
else:
    render_story_phase(temperature)
