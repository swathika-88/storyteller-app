import streamlit as st
from streamlit_quill import st_quill
import core.llm_helper as llm_helper
import core.local_ai_helper as local_ai_helper
from core.state_manager import save_current_session

def run_live_ai_diagnostics(text):
    # We do a quick check, if text length changed significantly, update
    new_summary = local_ai_helper.generate_live_summary(text)
    new_keywords = local_ai_helper.classify_tone(text)
    st.session_state.live_summary = new_summary
    st.session_state.live_keywords = new_keywords
    save_current_session()

def render_story_phase(temperature):
    st.markdown(f"### Interactive Editor: {st.session_state.session_title}")
    
    # Render WYSIWYG Editor
    # st_quill will return the HTML content string of the editor whenever the user clicks out or it re-renders.
    current_content = st_quill(
        value=st.session_state.story_content,
        placeholder="Write your story here...",
        html=True,
        key="quill_editor"
    )
    
    # Check if content was manually changed by user heavily
    if current_content and current_content != st.session_state.story_content:
        st.session_state.story_content = current_content
        run_live_ai_diagnostics(current_content)
        
    st.divider()

    # Story Controls
    user_contribution = st.text_input("Instruct the AI (Optional):", placeholder="Make a sudden stormy weather...", key="user_input")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("AI: Write Next Part", use_container_width=True, type="primary"):
            st.session_state.choices = None # Clear choices
            full_history = st.session_state.story_content
            
            with st.spinner("Writing the next chapter..."):
                try:
                    next_part = llm_helper.continue_story(
                        story_content=full_history,
                        user_input=user_contribution.strip(),
                        genre=st.session_state.genre,
                        rules=st.session_state.rules,
                        temperature=temperature
                    )
                    
                    # Open Source NER Highlight pass
                    with st.spinner("Highlighting named entities..."):
                        highlighted_part = local_ai_helper.highlight_keywords(next_part)
                    
                    # Append AI generated HTML chunk directly into the session content
                    st.session_state.story_content += highlighted_part
                    
                    # Run diagnostics
                    run_live_ai_diagnostics(st.session_state.story_content)
                    
                    st.rerun()
                except Exception as e:
                    st.error(f"Error: {e}")
                    
    with col2:
        if st.button("AI: Suggest Choices", use_container_width=True):
            full_history = st.session_state.story_content
            if user_contribution.strip():
                full_history += f"\n\nUser adds: {user_contribution.strip()}"
                
            with st.spinner("Analyzing branching paths..."):
                try:
                    choices_text = llm_helper.generate_choices(
                        story_content=full_history,
                        genre=st.session_state.genre,
                        rules=st.session_state.rules,
                        temperature=temperature
                    )
                    st.session_state.choices = choices_text
                except Exception as e:
                    st.error(f"Error: {e}")

    # Present Choices
    if st.session_state.choices:
        st.info("### Branching Options generated:\n" + st.session_state.choices)
        
        selected_choice = st.text_input("Type your choice to continue:", placeholder="I choose option 2...")
        if st.button("Proceed with Choice"):
            st.session_state.choices = None 
            full_history = st.session_state.story_content
            
            with st.spinner("Writing the next chapter..."):
                try:
                    next_part = llm_helper.continue_story(
                        story_content=full_history,
                        user_input=selected_choice.strip(),
                        genre=st.session_state.genre,
                        rules=st.session_state.rules,
                        temperature=temperature
                    )
                    
                    highlighted_part = local_ai_helper.highlight_keywords(next_part)
                    st.session_state.story_content += highlighted_part
                    
                    run_live_ai_diagnostics(st.session_state.story_content)
                    st.rerun()
                except Exception as e:
                    st.error(f"Error: {e}")
