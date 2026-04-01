import streamlit as st
from transformers import pipeline

@st.cache_resource
def load_summarizer():
    return pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

@st.cache_resource
def load_classifier():
    return pipeline("zero-shot-classification", model="cross-encoder/nli-roberta-base")

@st.cache_resource
def load_ner():
    # Token classification to highlight critical characters/locations/entities
    return pipeline("token-classification", model="dslim/bert-base-NER", aggregation_strategy="simple")

def generate_live_summary(text):
    if not text or len(text.split()) < 20:
        return "Gathering more story for summary..."
    
    # Clean up HTML tags if any came from Quill
    import re
    clean_text = re.sub(r'<[^>]+>', '', text)
    if len(clean_text.split()) < 20:
        return "Gathering more story for summary..."
        
    try:
        summarizer = load_summarizer()
        words_len = len(clean_text.split())
        max_l = min(130, max(20, words_len - 5))
        result = summarizer(clean_text, max_length=max_l, min_length=15, do_sample=False)
        return result[0]['summary_text']
    except Exception as e:
        return f"Summary pending..."

def classify_tone(text):
    if not text or len(text.split()) < 10:
        return []
        
    import re
    clean_text = re.sub(r'<[^>]+>', '', text)
    
    try:
        classifier = load_classifier()
        candidate_labels = ["Action", "Suspense", "Romantic", "Comedic", "Dark", "Mysterious", "Dramatic", "Epic"]
        result = classifier(clean_text, candidate_labels)
        # Return top 2 labels that score above 0.15
        top_labels = [label for label, score in zip(result['labels'], result['scores']) if score > 0.15][:2]
        return top_labels
    except Exception:
        return []

def highlight_keywords(text):
    if not text:
        return text
        
    try:
        ner = load_ner()
        # NER doesn't play well with HTML blocks, strip it for prediction but map back?
        # Actually, Quill returns HTML, so injecting HTML marks directly inside HTML text nodes requires parsing.
        # For simplicity, if we run it directly on the text chunk (assuming it's plain text):
        entities = ner(text)
        entities = sorted(entities, key=lambda x: x['start'], reverse=True)
        highlighted_text = text
        for ent in entities:
            # Highlight organizations, persons, locations, etc.
            start = ent['start']
            end = ent['end']
            word = text[start:end]
            color = "#a78bfa" # Default purple
            if ent['entity_group'] == 'PER': color = "#fbbf24" # Yellow
            elif ent['entity_group'] == 'LOC': color = "#34d399" # Green
            
            highlighted_text = highlighted_text[:start] + f'<mark style="background-color: {color}; color: #1e293b; border-radius: 4px; padding: 0 3px; font-weight: 600;">{word}</mark>' + highlighted_text[end:]
        return highlighted_text
    except Exception as e:
        return text
