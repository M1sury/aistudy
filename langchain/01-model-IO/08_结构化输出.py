import os
from typing import List

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import JsonOutputParser, PydanticOutputParser
from pydantic import BaseModel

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

# 1、定义要输出的 json 的格式
class Star(BaseModel):
    name:str
    age:int

class StarList(BaseModel):
    stars:List[Star]

new_llm = llm.with_structured_output(schema=StarList)
res = new_llm.invoke(input="帮我列出一些著名的中国动漫角色")

# 5、打印结果
print(res)
print(type(res))
