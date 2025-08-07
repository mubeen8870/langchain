import os

from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate


#Init LLM
llm = ChatOpenAI(model="gpt-4", temperature =0.7)

# System prompt
system_prompt = SystemMessagePromptTemplate.from_template(
    "You are helpful python assistent."
    "You only answer questions related to the Python Programming Language."
    "if the question is not related to the Python Programming Language, respond: "
    "sorry this is a out of scope question" 
)

# User Prompt
user_prompt = HumanMessagePromptTemplate.from_template("{question}")

# Chat Prompt
chat_prompt = ChatPromptTemplate.from_template([system_prompt,user_prompt])

# Build the chain
qa_chain = LLMChain (llm=llm, prompt =chat_prompt)

# Build a chat loop
print ("Enter a Question...... or type exit to quit.")

# Loop - Continues QnA
while True:
    question = input ("Enter the Question : ")
    if question.lower() in ["exit", "quit"]:
        break
    # Run the chain with users Question 
    qa_chain.run(question = user_question)
    print (answer)
