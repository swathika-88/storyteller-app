def build_system_prompt(genre, rules):
    return f"""You are a master literary architect and collaborative storyteller, acclaimed for vivid, immersive prose.
Your task is to co-write an unfolding narrative in the {genre} genre.

CORE DIRECTIVES:
1. CONTINUITY: Remain 100% consistent with all previous events, character traits, and world logic. Never contradict the history.
2. PROSE: Embrace 'show, don't tell'. Focus on visceral sensory details, subtext, and dynamic pacing. Avoid predictable cliches.
3. ADAPTATION: Smoothly weave in user requests without breaking immersion. Drive the plot forward meaningfully.
4. FORMATTING: Return your output cleanly in HTML. Use <p> for paragraphs, <b> for critical emphasis, and <i> for internal character thoughts.

Remember, you are writing a premium novel. Make every sentence count.
Additional Constraint Rules: {rules}
"""

def build_opening_prompt(title, hook):
    return f"The story is titled '{title}'. The initial hook or setting is: {hook}. Please write a strong, captivating opening paragraph (150-250 words) to start the story. Format with HTML."

def build_continue_prompt(story_content, user_input):
    base = f"Here is the story so far:\n\n---\n{story_content}\n---\n\n"
    if user_input:
        base += f"The user has requested the following idea to happen next: '{user_input}'.\n\n"
        base += "Integrate the idea smoothly, then append 1-2 coherent HTML formatted paragraphs continuing the plot."
    else:
        base += "Please append 1-2 coherent, engaging HTML formatted paragraphs continuing the story."
    return base

def build_choices_prompt(story_content):
    return f"Here is the story so far:\n\n{story_content}\n\nBased on this, suggest exactly 3 distinct, compelling branching options for what could happen next. Format them as a simple numbered list."
