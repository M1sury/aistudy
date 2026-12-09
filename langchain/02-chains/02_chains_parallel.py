import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel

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

parser = StrOutputParser()

prompt1 = PromptTemplate.from_template("把这个句子翻译成英文:{topic}") | llm | parser

prompt2 = PromptTemplate.from_template("把这个句子翻译成韩文:{topic}") | llm | parser

chains = RunnableParallel(
    en=prompt1,
    ko=prompt2,
)

result = chains.invoke({"topic": "我爱你"})
print(result["en"])
print(result["ko"])
