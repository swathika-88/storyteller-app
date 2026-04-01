import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
import core.prompts as prompts

load_dotenv()

# Initialize Google GenAI Client
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    client = genai.Client(api_key=api_key)
else:
    client = None

MODEL_ID = 'gemini-2.5-flash'

def generate_opening(title, genre, hook, temperature=0.7, rules=""):
    if not client: raise ValueError("API Key not found. Please set GEMINI_API_KEY in .env")
        
    system_prompt = prompts.build_system_prompt(genre, rules)
    user_prompt = prompts.build_opening_prompt(title, hook)
    
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=temperature,
        ),
    )
    return response.text.strip()

def continue_story(story_content, user_input, genre, rules, temperature):
    if not client: raise ValueError("API Key not found.")
        
    system_prompt = prompts.build_system_prompt(genre, rules)
    user_prompt = prompts.build_continue_prompt(story_content, user_input)
    
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=temperature,
        ),
    )
    return response.text.strip()

def generate_choices(story_content, genre, rules, temperature):
    if not client: raise ValueError("API Key not found.")
        
    system_prompt = prompts.build_system_prompt(genre, rules)
    user_prompt = prompts.build_choices_prompt(story_content)
    
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=temperature,
        ),
    )
    return response.text.strip()
