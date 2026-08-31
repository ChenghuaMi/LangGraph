import os

from langchain_core.messages import SystemMessage

from llm import LLM
from state import StudyState

_PROMPTS_DIR=os.path.join(os.path.dirname(__file__),"prompts")

def _load_prompt(filename: str) ->str:
    with open(os.path.join(_PROMPTS_DIR,filename)) as f:
        return f.read()


class StudyBuddyNodes:
    def __init__(self):
        self.llm = LLM().get_llm()
        self.system_prompt = _load_prompt("study_buddy.txt")

    def study_buddy_node(self,state: StudyState)->dict:
        system = SystemMessage(content=self.system_prompt)
        messages = [system] + state["messages"]
        response = self.llm.invoke(messages)
        return {"messages":[response]}