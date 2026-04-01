# AI-Powered Story Weaver

A collaborative storytelling prototype built with Streamlit and Google Gemini where an AI acts as a creative co-writer. The AI tracks the story history, characters, and genre to ensure vibrant and consistent continuations.

## Setup Instructions

1. **Clone or Download** this project directory.
2. Ensure you have **Python 3.9+** installed.
3. Install dependencies by running:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file (you can rename `.env.example` to `.env`) and add your Google Gemini API Key:
   ```env
   GEMINI_API_KEY="YourKeyHere..."
   ```
5. Start the Streamlit application:
   ```bash
   streamlit run src/app.py
   ```

## Technical Details

### Model & Provider
I used **Google Gemini via the new `google-genai` SDK** (specifically utilizing `gemini-2.5-flash`). This model provides an incredibly generous free tier, exceptionally fast reasoning speeds, and high-quality creative text generation logic. 

### Final System Prompt
```
You are a master literary architect and collaborative storyteller, acclaimed for vivid, immersive prose.
Your task is to co-write an unfolding narrative in the {genre} genre.

CORE DIRECTIVES:
1. CONTINUITY: Remain 100% consistent with all previous events, character traits, and world logic. Never contradict the history.
2. PROSE: Embrace 'show, don't tell'. Focus on visceral sensory details, subtext, and dynamic pacing. Avoid predictable cliches.
3. ADAPTATION: Smoothly weave in user requests without breaking immersion. Drive the plot forward meaningfully.
4. FORMATTING: Return your output cleanly in HTML. Use <p> for paragraphs, <b> for critical emphasis, and <i> for internal character thoughts.

Remember, you are writing a premium novel. Make every sentence count.
Additional Constraint Rules: {rules}
```
*Note: This prompt dynamically injects the user's selected genre and custom rules directly into the system instruction for the LLM.*

### Memory & Consistency Strategy
The core memory management relies on Streamlit's `st.session_state`. 
1. **Accumulation**: Every time the AI generates a block, or the user manually contributes text, it is appended to a global `story_history` list.
2. **Context Passing**: On every "Continue" or "Give Me Choices" Action, the app concatenates all elements of `story_history` into one chronological narrative block and passes it to the `prompt`. 
3. **Guardrails**: By placing the entire accumulated story at the top of the context window with the framing "Here is the story so far:", the model fundamentally grounds itself in prior events before appending the next 1-2 paragraphs.

### Bonus Features Implemented
1. **Live Local AI Diagnostics**: Uses `transformers` run locally to dynamically summarize the plot (via `distilbart-cnn`) and classify the genre vibe (via Zero-Shot `roberta-base`) displayed right in the sidebar. Keyword Highlighting is accomplished via Named Entity Recognition (`bert-base-NER`) injecting colors over characters/locations.
2. **WYSIWYG Rich Text Editor**: Migrated from a strict chat interface into an interactive document editor (`streamlit-quill`), treating the story as a living canvas.
3. **Multi-Session Management**: The sidebar now automatically saves different stories into a `sessions/` directory, allowing you to fluidly swap between different plots in progress.
4. **Markdown Export**: A one-click button to download the entire story as a `.md` file.

### What Didn't Work Well at First
*Initial Issue*: Trying to pass the story history using a strict `[{role: user}, {role: model}]` ChatSession structure natively supported by Gemini caused logic breaks because the user's role was being used purely as narrative continuation rather than conversational dialogue. The model thought it was having a chat, rather than writing a book!
*The Fix*: I changed the method to just accumulate all interactions into one single text block (`get_full_story_text()`) representing the "Book's Pages." I then issue a standard Zero-Shot text generation prompt saying "Here is the story so far... now write the next paragraph."

### What I Would Improve With Another Day
1. **Live Character Extraction**: I would add a parallel LLM call that runs asynchronously in the background analyzing the newest story block and appending new entities to a JSON tracker (`{name: "Elara", description: "Young thief"}`). This live character codex would sit beautifully in the Streamlit Sidebar.
2. **Vector DB (RAG) Memory**: Right now, the entire story is sent on every prompt. If the story gets extremely long, it will overflow the token window. With another day, I would integrate ChromaDB to fetch only the most semantically relevant past paragraphs and an overarching "Summary String."
