# write an Example which will answer the question
# What is the Captial of {India} = Delhi
# pip install langchain langchain-openai openai tiktoken
import os

from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain

#os.environ["OPENAI_API_KEY"] = "SK............................."

# Initialize the GPT-4 Model
simple_llm = ChatOpenAI(model="gpt-4", temperature=0.7)

# Define Prompt Template
user_prompt = ChatPromptTemplate.from_template("Who is PM of {country}")

# Build the Chain
chain = LLMChain (llm=simple_llm, prompt = user_prompt)

# Excute the chain
result = chain.run (country="India")

# Print Results
print (result)