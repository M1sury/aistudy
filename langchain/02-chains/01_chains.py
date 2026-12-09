import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()
base_url = os.getenv("OPENAI_BASE_URL")
api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("OPENAI_MODEL")

llm = init_chat_model(
    base_url=base_url,
    api_key=api_key,
    model=model_name,
    model_provider="openai",
    temperature=0.5,
    timeout=300,
    max_tokens=2000,
)

prompt_template = PromptTemplate.from_template("给我写一个关于{keyword}的笑话")

parser = StrOutputParser()

chains = prompt_template | llm | parser

result = chains.invoke({"keyword":"人工智能"})
print(result)

