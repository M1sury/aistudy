import os
from typing import List

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import JsonOutputParser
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

# 2、定义 JSON 输出解析器
json_parser = JsonOutputParser(pydantic_object=StarList)

# 3、生成 json 提示词模板：要求模型返回提示词信息
json_template = json_parser.get_format_instructions()

# 4、初始化提示词信息
messages = [
    {"role":"system","content":json_template},
    {"role": "user", "content": "请帮我列出一些著名的动漫角色"},
]

res = llm.invoke(input=messages)

# 5、打印结果
print(res.content)

result = json_parser.parse(res.content)
print(result)