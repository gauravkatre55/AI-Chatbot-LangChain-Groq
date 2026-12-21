from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

#load environment variables from .env file
load_dotenv()

#streamlit page configuration
st.set_page_config(
    page_title='Gaurav_Chatbot',
    page_icon='💬',
    layout='centered'
    
)
st.title('👋Gaurav_Gen_ChatBot')

## initialize chat history
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# show the chat history
for message in st.session_state.chat_history:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

## initialize ChatGroq instance
LLM= ChatGroq(
    model='openai/gpt-oss-120b',
    temperature=0.2
)

#create a text input for user queries
user_prompt = st.text_input('Ask me anything:')

if user_prompt:
    st.chat_message('user').markdown(user_prompt)
    
    #append user input and model response to chat history
    st.session_state.chat_history.append({'role':'user','content':user_prompt})
    
    response=LLM.invoke(
        input=[{'role':'system','content':'You are a helpful assistant.'},
               *st.session_state.chat_history]
    )
    
    assistant_response = response.content
    st.session_state.chat_history.append({'role':'assistant','content':assistant_response})
    
    with st.chat_message('assistant'):
        st.markdown(assistant_response)
   
