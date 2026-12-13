from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import  RunnableParallel, RunnableSequence, RunnablePassthrough, RunnableLambda

load_dotenv()

def word_count(joke: str) -> int:
  return len(joke.split())

prompt1  = PromptTemplate(
  template= "write a joke about {topic}",
  input_variables = ["topic"]
)

model = ChatOpenAI(model="gpt-4o-mini")

parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt1 ,model, parser)

parallel_chain = RunnableParallel({
  "joke" : RunnablePassthrough(),
  "word_count" : RunnableLambda(word_count)
  # or you can use a lambda function directly like this:
  # "word_count" : RunnableLambda(lambda joke: len(joke.split()))
})

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

result = final_chain.invoke({'topic':'AI'})

print(f"Joke: {result['joke']}\nWord Count: {result['word_count']}")