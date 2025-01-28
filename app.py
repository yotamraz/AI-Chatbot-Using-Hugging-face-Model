import os
import streamlit as st
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint

# Load environment variables from .env file
load_dotenv()

# Retrieve tokens from environment variables
hf_token = os.getenv("HF_TOKEN")
huggingfacehub_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

if not huggingfacehub_token:
    raise ValueError("HUGGINGFACEHUB_API_TOKEN is not set in the environment or .env file.")

# Set the Hugging Face API token in the environment
os.environ['HUGGINGFACEHUB_API_TOKEN'] = huggingfacehub_token

# Define the repository ID
repo_id = "mistralai/Mistral-7B-Instruct-v0.2"

# Initialize the Hugging Face Endpoint
llm = HuggingFaceEndpoint(
    repo_id=repo_id,
    max_length=128,
    temperature=0.7
)

# Streamlit Interface
st.title("AI Chatbot")
st.write("This is an interactive chatbot. Type your question below and press enter to interact!")

# Sidebar for customization (optional)
with st.sidebar:
    st.header("Settings")
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7, step=0.1)
    max_length = st.slider("Max Length", min_value=50, max_value=512, value=128, step=10)
    st.write("Adjust the temperature and max length to change the chatbot's behavior.")

# Chat history
if 'history' not in st.session_state:
    st.session_state['history'] = []

# Display previous conversation with a smooth UI
for message in st.session_state['history']:
    if message['role'] == 'User':
        st.markdown(f"**User**: {message['content']}")
    else:
        st.markdown(f"**Chatbot**: {message['content']}")

# User input section
user_input = st.text_input("You: ", "", key="input_field")

# Button to send input and invoke the model
if st.button("Send"):
    if user_input:
        # Add user input to history
        st.session_state['history'].append({"role": "User", "content": user_input})

        # Get the model's response
        try:
            # Adjusting temperature and max_length dynamically based on sidebar
            llm = HuggingFaceEndpoint(
                repo_id=repo_id,
                max_length=max_length,
                temperature=temperature
            )
            response = llm.invoke(user_input)

            # Add model response to history
            st.session_state['history'].append({"role": "Chatbot", "content": response})

            # Display the chatbot's response
            st.write(f"**Chatbot**: {response}")
        except Exception as e:
            st.write(f"Error: {e}")

# Clear conversation button
if st.button("Clear Conversation"):
    st.session_state['history'] = []
    st.experimental_rerun()

# Add a chatbot-like look with some styling
st.markdown("""
    <style>
        .css-18e3th9 {padding-top: 0;}
        .stTextInput input {border-radius: 10px;}
        .stButton>button {background-color: #0061F2; color: white; border-radius: 10px;}
        .stButton>button:hover {background-color: #0052CC;}
    </style>
""", unsafe_allow_html=True)
