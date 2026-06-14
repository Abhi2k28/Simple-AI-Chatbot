import json
import random
import re
import streamlit as st
import nltk
from nltk.stem import PorterStemmer

# 1. Download necessary NLTK data safely
try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

# 2. Define the Stemmer tool
stemmer = PorterStemmer()

# 3. Load the Intents Data
with open('intents.json', 'r') as file:
    data = json.load(file)

# 4. NLP Helper Functions
def clean_and_tokenize(text):
    """Lowercase, remove punctuation, and split into words."""
    text = re.sub(r'[^\w\s]', '', text.lower())
    tokens = nltk.word_tokenize(text)
    # Stemming reduces words to their root form (e.g., "running" -> "run")
    stemmed_tokens = [stemmer.stem(word) for word in tokens]
    return stemmed_tokens

def get_bot_response(user_input):
    """Matches user input tokens against defined intent patterns."""
    user_tokens = clean_and_tokenize(user_input)
    
    if not user_tokens:
        return "I didn't quite catch that. Could you say it differently?"

    # Loop through intents to find a pattern match
    for intent in data['intents']:
        for pattern in intent['patterns']:
            pattern_tokens = clean_and_tokenize(pattern)
            
            # Check if any user words match the pattern words
            if any(word in user_tokens for word in pattern_tokens):
                return random.choice(intent['responses'])
                
    return "I'm sorry, I'm a bit simple right now and don't understand that yet. Can you try asking something else?"

# 5. Streamlit Web UI Setup
st.set_page_config(page_title="Simple AI Chatbot", page_icon="🤖")
st.title("🤖 Simple Rule-Based Chatbot")
st.write("Welcome! This minor project demonstrates tokenization, stemming, and pattern-matching NLP concepts.")

# Initialize chat history in session memory so it doesn't disappear on refresh
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if user_query := st.chat_input("Type your message here..."):
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_query)
    st.session_state.messages.append({"role": "user", "content": user_query})

    # Generate and display bot response
    bot_reply = get_bot_response(user_query)
    with st.chat_message("assistant"):
        st.markdown(bot_reply)
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})