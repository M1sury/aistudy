import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()
base_url = os.getenv("OPENAI_BASE_URL")
api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("OPENAI_MODEL")

# 便宜模型
cheap_llm = init_chat_model(
    base_url=base_url,
    api_key=api_key,
    model=model_name,
    model_provider="openai",
    temperature=0.5,
    timeout=300,
    max_tokens=2000,
)

# 贵的模型
exp_llm = init_chat_model(
    base_url=base_url,
    api_key=api_key,
    model=model_name,
    model_provider="openai",
    temperature=0.5,
    timeout=300,
    max_tokens=2000,
)

# 评判模型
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

prompt1 = PromptTemplate.from_template("对这首诗进行赏析:{poem}")

prompt2 = PromptTemplate.from_template("对这首诗进行赏析:{poem}")
prompt3 = PromptTemplate.from_template("对于以下两种赏析结果进行总结。第一种：{result_ds},第二种:{result_qwen}")

chain1 = prompt1 | cheap_llm | parser
chain2 = prompt2 | exp_llm | parser
chain3 = prompt3 | llm | parser

chains = {
             "result_ds": chain1,
             "result_qwen": chain2
         } | chain3

poem = "白日依山，黄河入海。世间万物，皆有裂痕"
result = chains.invoke({"poem": poem})
print(result)