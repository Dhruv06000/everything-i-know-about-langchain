from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableParallel, RunnableSequence

load_dotenv()


prompt1  = PromptTemplate(
  template= "write a tweet about {topic}",
  input_variables = ["topic"]
)

model = ChatOpenAI(model="gpt-4o-mini")

parser = StrOutputParser()

prompt2 = PromptTemplate(
  template ='Generate a Linkedin post about {topic}',
  input_variables = ["topic"]
)

chain = RunnableParallel({
  "tweet" : RunnableSequence( prompt1 , model , parser),
  "linkedin" : RunnableSequence( prompt2, model, parser)
})

result=chain.invoke({"topic" : "AI"})

print(f"Tweet: {result['tweet']}")
print(f"LinkedIn Post: {result['linkedin']}")
