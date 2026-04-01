import streamlit as st
import core.llm_helper as llm_helper
import core.local_ai_helper as local_ai_helper
from core.state_manager import save_current_session

def render_setup_phase(temperature):
    st.markdown("### 📝 New Story Session")
    with st.container(border=True):
        title = st.text_input("Story Title", value=st.session_state.session_title, placeholder="The Lost Relic of Aethelgard")
        hook = st.text_area("Initial Hook / Setting", placeholder="In a world where magic is powered by memories, a young thief named Elara discovers a gemstone that holds the memories of a forgotten god...", height=150)
        
        if st.button("🚀 Start the Story", use_container_width=True, type="primary"):
            if title.strip() and hook.strip():
                st.session_state.session_title = title
                with st.spinner("Weaving the opening lines..."):
                    try:
                        opening = llm_helper.generate_opening(
                            title=title,
                            genre=st.session_state.genre,
                            hook=hook,
                            temperature=temperature,
                            rules=st.session_state.rules
                        )
                        # Highlight keywords dynamically on the first pass
                        highlighted_opening = local_ai_helper.highlight_keywords(opening)
                        
                        st.session_state.story_content = f"<h2>{title}</h2>" + highlighted_opening
                        st.session_state.is_started = True
                        save_current_session()
                        st.rerun()
                    except Exception as e:
                        if "API Key" in str(e):
                            st.error("API Key not set! Please check your .env file.")
                        else:
                            st.error(f"Generation failed: {e}")
            else:
                st.warning("Please provide a Title and an Initial Hook.")
