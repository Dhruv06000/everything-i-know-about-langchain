from langchain_core.output_parsers import JsonOutputParser
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

# 1. Load your already-downloaded local model from ~/.cache/huggingface/hub
llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-3B-Instruct",
    task="text-generation",
    pipeline_kwargs={
        "max_new_tokens": 512,
        "temperature": 0.1,
        "return_full_text": False,  # Crucial so the parser only sees the AI's reply, not your prompt
    },
)

model = ChatHuggingFace(llm=llm)
parser = JsonOutputParser()

prompt = PromptTemplate(
    template="Give me 5 facts about {topic} \n {format_instruction}",
    input_variables=["topic"],
    partial_variables={"format_instruction": parser.get_format_instructions()},
)

chain = prompt | model | parser

result = chain.invoke({"topic": "black hole"})
print(result)





