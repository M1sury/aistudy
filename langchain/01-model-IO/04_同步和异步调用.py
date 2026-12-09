import asyncio
import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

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


async def llm_async_call():
    # 异步调用
    return await llm.ainvoke(input="帮我写一个 Java 的冒泡排序")

if __name__ == "__main__":
    # 同步调用
    res = llm.invoke(input="帮我写一个 Java 的冒泡排序")
    print(res)
    # 异步调用
    res = asyncio.run(llm_async_call())
    print(res)
