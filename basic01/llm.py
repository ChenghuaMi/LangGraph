from langchain_openai import ChatOpenAI

from conf import Key,BaseUrl

class LLM:
    def __init__(self):
        self.llm = ChatOpenAI(
            model="qwen3-max",
            api_key=Key,
            base_url=BaseUrl,
        )
    def get_llm(self):
        return self.llm

