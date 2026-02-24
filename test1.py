from google import genai
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
client = genai.Client(api_key="AIzaSyAZmpYG06V4lJUYhVNDInXEH7CGRmwRr8A")

st.header("Reasearch Tool")

user_input = st.text_input("Enter your prompt")
if st.button("Summarize"):
    st.text(user_input)
    st.write(result.content)






    
