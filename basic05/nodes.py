import os
from langchain_core.messages import SystemMessage

from llm import LLM
from tools import TOOLS
from state import FinanceState

_PROMPTS_DIR=os.path.join(os.path.dirname(__file__),"prompts")

def _load_prompt(filename:str) ->str:
    with open(os.path.join(_PROMPTS_DIR,filename),'r') as f:
        return f.read()

class FinanceNodes:
    def __init__(self):
        llm = LLM().get_llm()
        self.llm_with_tools = llm.bind_tools(TOOLS)
        self.system_prompt = _load_prompt("system.txt")

    def agent_node(self,state: FinanceState) ->dict:
        messages = [SystemMessage(content=self.system_prompt)] + state["messages"]
        response = self.llm_with_tools.invoke(messages)
        return {"message": [response]}
