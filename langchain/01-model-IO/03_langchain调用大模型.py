import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage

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
    timeout=30,
    max_tokens=2000,
)
# 参数类型：字符串
res = llm.invoke(input="帮我写一个 Java 的冒泡排序")

# 参数类型：列表
list_messages = [
    SystemMessage(content="你是一个脱口秀演员"),
    HumanMessage(content="今天过得怎么样？")
]
list_res = llm.invoke(input=list_messages)
print(list_res)

# 参数类型：元组
tuple_messages = [
    ("system","你是一个翻译"),
    ("human", "翻译一下吴彦祖真帅"),
]
tuple_res = llm.invoke(input=tuple_messages)
print(tuple_res)

# 参数类型：字典
dict_messages = [
    {"role":"system","content":"你是一个厨师"},
    {"role": "human", "content": "翻译一下吴彦祖真帅"},
]
dict_res = llm.invoke(input=dict_messages)

print(dict_res)
