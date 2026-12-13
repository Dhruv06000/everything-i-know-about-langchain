from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini",temperature=0.7)

prompt = PromptTemplate(
  template="Suggest a catchy blog title about {topic}.",
  input_variables=["topic"]
)

topic = input("Enter the topic:")

formatted_prompt = prompt.format(topic=topic)

result = llm.invoke(formatted_prompt)

print(f"Generated blog title: {result.content}")