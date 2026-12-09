import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate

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

# 当开发者直接使用HumanMessage (" ")时，框架会将其视为字面字符串处理，不会进行变量替换。
messages = [
    SystemMessage("你是一个{worker}"),
    HumanMessage("如何学习{query}的问题")
]

# 创建提示词模板对象
cpt = ChatPromptTemplate.from_messages(messages)
cpt_template = cpt.invoke(input={"worker": "科学家", "query": "火星"})
print("Formatted messages:")
for msg in cpt_template.to_messages():
    print(msg)

messages = [
    ("system","你是一个{worker}"),
    ("human","如何学习{query}的问题")
]

# 创建提示词模板对象
cpt = ChatPromptTemplate.from_messages(messages)
cpt_template = cpt.invoke(input={"worker": "科学家", "query": "火星"})
print("Formatted messages:")
for msg in cpt_template.to_messages():
    print(msg)

# 调用大模型
# for chunk in llm.stream(input=cpt_template):
#     print(chunk.content, end="")
