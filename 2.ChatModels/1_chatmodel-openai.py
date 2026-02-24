from langcain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
#temp is creativity parameter 
"""
Lower values-------------0.0-0.3 = More deterministic and predictable
Higher Values------------0.7-1.5 = More random, creative and diverse

"""
model = ChatOpenAI(model='', temperature=)
#question here
result = model.invoke("")

print(result.content)

