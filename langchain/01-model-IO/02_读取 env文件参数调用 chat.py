from dotenv import load_dotenv

from src.llm_config import get_chat_openai


def main():
    load_dotenv()
    llm = get_chat_openai()
    res = llm.invoke(input="你是谁？")
    print(res)


if __name__ == "__main__":
    main()
