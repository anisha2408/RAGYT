from langchain_openai import ChatOpenAI
import os


class LLMManager:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="openai/gpt-4o-mini",
            api_key=os.getenv("OPENROUTER_API_KEY"),
            base_url="https://openrouter.ai/api/v1",
            temperature=0,
            max_tokens=100
        )