import os

from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import ChatPromptTemplate,  SystemMessagePromptTemplate, HumanMessagePromptTemplate

#os.environ["OPENAI_API_KEY"] = "SK............................."

# Init LLM
llm = ChatOpenAI(model="gpt-4", temperature =0.7)

# Build User and System Prompt
system_message = SystemMessagePromptTemplate.from_template("You have access to the real-time knowledge up to year 2025"\
"as of today and you must answer with current information. Always provide the latest and accurate answer. Do not refer old or outdated"                                                          
user_message = HumanMessagePromptTemplate.from_template("Who is the president of {country}?")

# Build the Chat Prompt = system_message + user_message
chat_prompt = ChatPromptTemplate.from_messages([system_message,user_message ])

# Build the Chain
chain = LLMChain (llm=llm, prompt = chat_prompt)

# Run the chain
result = chain.run(country="USA")

# Print Result
print (result)