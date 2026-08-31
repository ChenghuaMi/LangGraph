import os.path

from state import SupportState

from llm import LLM

_PROMPTS_DIR=os.path.join(os.path.dirname(__file__),"prompts")

def _load_prompt(filename:str)->str:
    with open(os.path.join(_PROMPTS_DIR,filename),"r",encoding="utf-8") as f:
        return f.read()

class SupportNodes:
    def __init__(self):
        self.llm = LLM().get_llm()
        self.classify_prompt = _load_prompt("classify.txt")
        self.billing_prompt = _load_prompt("billing.txt")
        self.technical_prompt = _load_prompt("technical.txt")
        self.general_prompt = _load_prompt("general.txt")

    def classify_node(self,state: SupportState)->dict:
        prompt = self.classify_prompt.format(message=state["message"])
        response = self.llm.invoke(prompt)
        raw = self._extract_text(response).strip().lower()
        category = raw if raw in ("billing","technical","general") else "general"
        return {"category":category}

    def billing_node(self,state: SupportState) ->dict:
        prompt = self.billing_prompt.format(message=state["message"])
        return {"response":self._extract_text(self.llm.invoke(prompt)).strip()}

    def technical_node(self,state: SupportState)->dict:
        prompt = self.technical_prompt.format(message=state["message"])
        return {"response": self._extract_text(self.llm.invoke(prompt)).strip()}

    def general_node(self,state: SupportState)->dict:
        prompt = self.general_prompt.format(message=state["message"])
        return {
            "response": self._extract_text(self.llm.invoke(prompt)).strip()
        }


    def _extract_text(self,response)->str:
        content = response.content
        if isinstance(content,list):
            return " ".join(
                block.get("text","")
                for block in content
                if isinstance(block,dict) and block.get("type") == "text"
            )
        return content
