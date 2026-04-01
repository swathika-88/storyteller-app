import streamlit as st
import uuid
from core.state_manager import reset_story, get_session_list, load_session

def render_sidebar():
    with st.sidebar:
        st.title("🎛️ Weaver Controls")
        
        # Session Management
        sessions = get_session_list()
        session_opts = ["--- New Session ---"] + [f"{s['title']} ({s['id'][:8]})" for s in sessions]
        
        selected = st.selectbox("📝 Switch Chat Session", session_opts, key="session_picker")
        
        if selected == "--- New Session ---" and st.session_state.is_started and st.button("Start Fresh"):
            reset_story()
            st.rerun()
        elif selected != "--- New Session ---":
            # Find ID
            sel_id = selected.split("(")[-1].strip(")")
            if st.session_state.session_id and not st.session_state.session_id.startswith(sel_id):
                # Switch session
                full_selected = next(s['id'] for s in sessions if sel_id in s['id'])
                if st.button("Load Selected Session"):
                    load_session(full_selected)
                    st.rerun()
            
        st.divider()
        temperature = st.slider("Creativity", min_value=0.0, max_value=2.0, value=0.7, step=0.1)
        st.session_state.genre = st.selectbox(
            "Current Genre", 
            ["Fantasy", "Sci-Fi", "Mystery", "Romance", "Horror", "Comedy", "Cyberpunk", "Non-fiction"], 
            index=["Fantasy", "Sci-Fi", "Mystery", "Romance", "Horror", "Comedy", "Cyberpunk", "Non-fiction"].index(st.session_state.genre)
        )
        st.session_state.rules = st.text_area(
            "Story Rules", 
            value=st.session_state.rules, 
        )
        
        if st.session_state.is_started:
            st.divider()
            st.subheader("🤖 Live Analytics")
            
            # Live Open Source Summarizer Window
            with st.expander("Live Summary (BART)", expanded=True):
                st.write(st.session_state.live_summary)
                
            # Zero-Shot Classification Box
            with st.expander("Classification (RoBERTa)", expanded=True):
                if st.session_state.live_keywords:
                    tags_html = " ".join([f'<span style="background: rgba(139, 92, 246, 0.2); padding: 4px 8px; border-radius: 4px; font-size: 0.8rem; margin-right: 4px;">{tag}</span>' for tag in st.session_state.live_keywords])
                    st.markdown(tags_html, unsafe_allow_html=True)
                else:
                    st.write("Gathering data...")
            
            st.divider()
            
            # Download Markdown
            md_text = f"# {st.session_state.session_title}\n\n**Genre**: {st.session_state.genre}\n\n" + st.session_state.story_content
            st.download_button(
                label="💾 Export as Markdown",
                data=md_text,
                file_name=f"{st.session_state.session_title.replace(' ', '_')}.md",
                mime="text/markdown"
            )
            
        return temperature
