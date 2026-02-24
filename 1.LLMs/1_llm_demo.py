from langchain_openai import OpenAI
from dotenv import load_dotenv

#for loading in the API key from the .env file into this file so that it can hit the api 
#load_dotenv()

llm = OpenAI(model='gpt-')

#enter your question here
llm.invoke("")

print(results)

