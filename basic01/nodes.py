from llm import LLM
from state import QAState

class QANodes:
    def __init__(self):
        self.llm = LLM().get_llm()

    def answer_node(self,state: QAState):
        response=self.llm.invoke(state["question"])
        content = response.content
        if isinstance(content,list):
            content=" ".join(
                block.get("text","")
                for block in content
                if isinstance(block,dict) and block.get("type") == "text"
            )
        return {"answer":content}