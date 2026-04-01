import streamlit as st
import uuid
import json
import os

SESSIONS_DIR = "sessions"
os.makedirs(SESSIONS_DIR, exist_ok=True)

def init_session_state():
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())
        
    defaults = {
        "story_content": "", # For Quill editor single-document approach
        "session_title": "Untitled Story",
        "genre": "Fantasy",
        "rules": "",
        "is_started": False,
        "choices": None,
        "live_summary": "Loading...",
        "live_keywords": [],
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def save_current_session():
    # Only save if started
    if not st.session_state.is_started: return
        
    data = {
        "session_id": st.session_state.session_id,
        "session_title": st.session_state.session_title,
        "story_content": st.session_state.story_content,
        "genre": st.session_state.genre,
        "rules": st.session_state.rules,
        "live_summary": st.session_state.live_summary,
        "live_keywords": st.session_state.live_keywords
    }
    
    path = os.path.join(SESSIONS_DIR, f"{st.session_state.session_id}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def load_session(session_id):
    path = os.path.join(SESSIONS_DIR, f"{session_id}.json")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        st.session_state.session_id = data["session_id"]
        st.session_state.session_title = data.get("session_title", "Untitled")
        st.session_state.story_content = data.get("story_content", "")
        st.session_state.genre = data.get("genre", "Fantasy")
        st.session_state.rules = data.get("rules", "")
        st.session_state.live_summary = data.get("live_summary", "")
        st.session_state.live_keywords = data.get("live_keywords", [])
        st.session_state.is_started = True
        st.session_state.choices = None

def get_session_list():
    sessions = []
    for f in os.listdir(SESSIONS_DIR):
        if f.endswith(".json"):
            with open(os.path.join(SESSIONS_DIR, f), "r", encoding="utf-8") as fp:
                try:
                    data = json.load(fp)
                    sessions.append({
                        "id": data["session_id"],
                        "title": data.get("session_title", "Untitled")
                    })
                except:
                    pass
    return sessions

def reset_story():
    st.session_state.session_id = str(uuid.uuid4())
    st.session_state.session_title = "Untitled Story"
    st.session_state.story_content = ""
    st.session_state.choices = None
    st.session_state.is_started = False
    st.session_state.live_summary = ""
    st.session_state.live_keywords = []
