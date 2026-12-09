import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_openai import ChatOpenAI


def get_chat_openai() -> ChatOpenAI:
    """加载 .env 文件并返回 ChatOpenAI 实例"""
    load_dotenv()
    base_url = os.getenv("OPENAI_BASE_URL")
    api_key = os.getenv("OPENAI_API_KEY")
    model_name = os.getenv("OPENAI_MODEL")
    return ChatOpenAI(base_url=base_url, api_key=api_key, model=model_name)


def get_llm():
    """加载 .env 文件并返回 ChatOpenAI 实例"""
    load_dotenv()
    base_url = os.getenv("OPENAI_BASE_URL")
    api_key = os.getenv("OPENAI_API_KEY")
    model_name = os.getenv("OPENAI_MODEL")
    return init_chat_model(base_url=base_url, api_key=api_key, model=model_name)
