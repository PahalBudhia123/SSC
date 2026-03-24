"""import google.generativeai as gogai
import os
from dotenv import load_dotenv

# Load environment variables from a .env file.
load_dotenv()

def categorize_item_gemini(item_name: str) -> str:
    
    Classifies a shopping item into a predefined category using the Gemini API.
    
    This version includes robust error handling and debug statements to pinpoint issues.
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("DEBUG: Error - GEMINI_API_KEY not found. Please check your .env file.")
        return "Uncategorized"

    gogai.configure(api_key=api_key)

    prompt = (
        f"Classify the shopping item '{item_name}' into one of these exact categories: "
        f"Groceries, Household, Medicines, Others.\n"
        f"Respond with only the category name, nothing else."
    )

    try:
        model = gogai.GenerativeModel("gemini-1.5-pro")
        response = model.generate_content(
            prompt,
            generation_config= {
                "temperature": 0.0,
                "max_output_tokens": 20
            }
        )
        
        # This will print the full, raw response object to the terminal.
        print(f"DEBUG: Gemini raw response for '{item_name}': {response}")
        
        # Check for a valid response object and its text content.
        if response and response.text:
            category = response.text.strip()
            print(f"DEBUG: Extracted category: '{category}'")

            valid_categories = {"Groceries", "Household", "Medicines", "Others"}
            if category in valid_categories:
                return category
            else:
                print(f"DEBUG: Gemini returned an unexpected category: '{category}'")
                return "Uncategorized"
        else:
            print(f"DEBUG: Gemini returned an empty or invalid text response for '{item_name}'.")
            
            if hasattr(response, 'prompt_feedback') and response.prompt_feedback:
                 print(f"DEBUG: Prompt feedback: {response.prompt_feedback}")
                 
            return "Uncategorized"

    except Exception as e:
        # This block is for general API or network errors.
        print(f"DEBUG: AI categorization failed for '{item_name}' with an exception: {e}")
        return "Uncategorized"
    
import os
import json
from dotenv import load_dotenv

# We use 'from google import genai' for the modern SDK
from google import genai

# Load environment variables from a .env file.
load_dotenv()

# Global Client Initialization (for simplicity in this example)
# In a real app, this should be done in your service initialization
API_KEY = os.getenv("GEMINI_API_KEY")
if API_KEY:
    try:
        GEMINI_CLIENT = genai.Client(api_key=API_KEY)
    except Exception as e:
        print(f"ERROR: Failed to initialize Gemini Client: {e}")
        GEMINI_CLIENT = None
else:
    print("ERROR: GEMINI_API_KEY not found. API calls will fail.")
    GEMINI_CLIENT = None


def categorize_item_gemini(item_name: str) -> str:
    
    Classifies an item using a simple text prompt and robust safety checks.
    
    
    if GEMINI_CLIENT is None:
        print("DEBUG: FAILURE POINT 1: Gemini Client not initialized (API Key issue).")
        return "Uncategorized"

    model_to_use = 'gemini-2.5-flash'
    valid_categories = {"Groceries", "Household", "Medicines", "Others"}
    
    # Prompt is designed to be very strict
    prompt = (
        f"Classify the shopping item '{item_name}' into one of these exact categories: "
        f"{', '.join(valid_categories)}.\n"
        f"RESPOND with ONLY the category name, nothing else. Do not add quotes, punctuation, or extra words."
    )

    try:
        # Call the API using the client
        response = GEMINI_CLIENT.models.generate_content(
            model=model_to_use,
            contents=prompt,
            config=genai.types.GenerateContentConfig(
                temperature=0.0,
                max_output_tokens=30,
            ),
        )

        # --- CRITICAL SAFETY & TEXT EXTRACTION ---
        
        # 1. Check for prompt/candidate blocking (The reason for 'None' in the past)
        if not response.candidates:
            feedback = getattr(response, 'prompt_feedback', None)
            if feedback and feedback.block_reason:
                print(f"DEBUG: FAILURE POINT 2: RESPONSE BLOCKED! Reason: {feedback.block_reason.name}")
                return "Uncategorized"
            
            print("DEBUG: FAILURE POINT 2: No candidates returned (Unknown block/error).")
            return "Uncategorized"

        # 2. Extract text (response.text is preferred)
        raw_text = getattr(response, 'text', None)
        
        if raw_text is None:
            print("DEBUG: FAILURE POINT 3: Extracted text is None.")
            return "Uncategorized"
            
        print(f"DEBUG: RAW MODEL TEXT RECEIVED: '{raw_text}'")

        # 3. Clean the returned text robustly
        category = raw_text.strip()
        category = category.strip('\'"')
        category = category.capitalize()
        print(f"DEBUG: CLEANED CATEGORY FOR CHECK: '{category}'")

        # 4. Final Validation
        if category in valid_categories:
            print(f"DEBUG: SUCCESS: Category '{category}' is valid.")
            return category

        print(f"DEBUG: FAILURE POINT 4: Model returned text not in valid categories: '{category}'")
        return "Uncategorized"

    except Exception as e:
        # Catches network errors, timeouts, etc.
        print(f"DEBUG: FAILURE POINT 5: Uncaught API/Network Error: {e}")
        return "Uncategorized"


import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def categorize_item_openai(item_name: str) -> str:
    # 1. Initialization
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    valid_categories = ["Groceries", "Household", "Medicines", "Others"]

    # 2. System Prompt for strictness
    system_prompt = (
        "You are a strict category classifier. Classify the user's item into ONLY one of these exact categories: "
        f"{', '.join(valid_categories)}."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Categorize this item: {item_name}"}
            ],
            temperature=0.0,
            max_tokens=20
        )
        
        # 3. Extraction and Cleaning
        raw_category = response.choices[0].message.content
        category = raw_category.strip().strip('\'"').capitalize()
        
        if category in valid_categories:
            print(f"DEBUG: SUCCESS: Category '{category}' is valid.")
            return category
        else:
            print(f"DEBUG: FAILURE: OpenAI returned unexpected category: '{raw_category}'")
            return "Uncategorized"

    except Exception as e:
        print(f"DEBUG: API Error: {e}")
        return "Uncategorized"
"""
import os
import json
from dotenv import load_dotenv
from openai import OpenAI # The OpenRouter API is fully compatible with the OpenAI Python SDK
import logging

# Configure basic logging to see the failure point clearly
logging.basicConfig(level=logging.DEBUG)
log = logging.getLogger(__name__)

# --- CONFIGURATION ---
# Load environment variables from a .env file.
load_dotenv()

# The best all-around free model for future-proofing
OPENROUTER_MODEL = "meta-llama/llama-3.3-8b-instruct:free"

# --- API KEY SANITIZATION ROUTINE ---
API_KEY_RAW = os.getenv("OPENROUTER_API_KEY")

if API_KEY_RAW:
    try:
        # CRITICAL FIX: Explicitly decode/encode to UTF-8/ASCII to strip non-standard characters.
        # This will convert the string to ASCII, ignoring any problematic Unicode characters,
        # which should allow the key to pass the underlying requests library checks.
        API_KEY_CLEAN = API_KEY_RAW.encode('ascii', 'ignore').decode('ascii').strip()
        log.debug("Sanitization success. Problematic characters stripped if present.")
        
    except Exception as e:
        # Fallback if the encode/decode fails for a strange reason
        log.error(f"Sanitization failed with exception: {e}")
        API_KEY_CLEAN = None
else:
    API_KEY_CLEAN = None
# ---------------------

# Initialize the OpenAI Client, pointing it to OpenRouter's URL
OPENROUTER_CLIENT = None
if API_KEY_CLEAN:
    try:
        # Initialize client with the clean, ASCII-safe key
        OPENROUTER_CLIENT = OpenAI(
            api_key=API_KEY_CLEAN, 
            base_url="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://your-app-domain.com", 
                "X-Title": "Smart Shopping Assistant",
            }
        )
        log.info(f"OpenRouter Client initialized successfully with sanitized key.")
    except Exception as e:
        log.error(f"ERROR: Failed to initialize OpenRouter Client during startup: {e}")
        OPENROUTER_CLIENT = None
else:
    log.error("FAILURE POINT 1: OPENROUTER_API_KEY is missing or empty after loading.")


def categorize_item_gemini(item_name: str) -> str:
    """
    Classifies an item using the OpenRouter API with the free Llama 3.3 model.
    """
    
    if OPENROUTER_CLIENT is None:
        log.error("DEBUG: FAILURE POINT 1: OpenRouter Client not initialized.")
        return "Uncategorized"

    valid_categories = {"Groceries", "Household", "Medicines", "Others"}
    
    # System Prompt: Strict instructions for single-word output
    system_prompt = (
        "You are a shopping category classifier. Classify the user's item into "
        "ONLY one of these exact categories: Groceries, Household, Medicines, Others.\n"
        "Your response must contain ONLY the category name and nothing else."
    )

    try:
        log.debug(f"Attempting categorization for: {item_name} using {OPENROUTER_MODEL}")
        
        # The API call uses the already sanitized client
        response = OPENROUTER_CLIENT.chat.completions.create(
            model=OPENROUTER_MODEL, 
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Item to categorize: {item_name}"}
            ],
            temperature=0.0,
            max_tokens=20 
        )

        # --- TEXT EXTRACTION & CLEANING ---
        raw_text = response.choices[0].message.content
        
        if not raw_text:
            log.warning("DEBUG: FAILURE POINT 2: Empty response from model (Quota/Safety block).")
            return "Uncategorized"

        log.debug(f"RAW MODEL TEXT RECEIVED: '{raw_text}'")

        # Clean the returned text robustly
        category = raw_text.strip().strip('\'"')
        category = category.capitalize()
        log.debug(f"CLEANED CATEGORY FOR CHECK: '{category}'")

        # Final Validation
        if category in valid_categories:
            log.info(f"DEBUG: SUCCESS: Category '{category}' is valid.")
            return category

        log.warning(f"DEBUG: FAILURE POINT 4: Model returned text not in valid list: '{category}'")
        return "Uncategorized"

    except Exception as e:
        # Catches network errors, quota exceeded errors, etc., which should now be cleanly logged
        log.error(f"DEBUG: FAILURE POINT 5: Uncaught API/Network Error: {e}")
        return "Uncategorized"
