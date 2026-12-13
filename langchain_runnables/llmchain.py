from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_chains import LLMChain

load_dotenv()


llm = OpenAI(model="gpt-3.5-turbo-instruct",temperature=0.7)

prompt= PromptTemplate(
  template="Suggest a catchy blog title about {topic}.",
  input_variables=["topic"]
)

chain = LLMChain(llm= llm , prompt=prompt)

topic = input("Enter the Topic:")
result= chain.run(topic)

print(f"Generated Blog title :{result}")