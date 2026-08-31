import os

from llm import LLM
from state import TopicState

__PROMPTS_DIR=os.path.join(os.path.dirname(__file__),"prompt")

def _load_promt(filename: str)->str:
    with open(os.path.join(__PROMPTS_DIR,filename),"r",encoding="utf-8") as f:
        return f.read()


class TopicNodes:
    def __init__(self):
        self.llm = LLM().get_llm()
        self.expand_prompt = _load_promt("expand_node.txt")
        self.refine_prompt=_load_promt("refine_node.txt")

    def expand_node(self,state: TopicState) ->dict:
        prompt = self.expand_prompt.format(topic=state["topic"])
        response = self.llm.invoke(prompt)
        content = self._extract_text(response)
        lines = [
            f"[Expand] {ln.strip()}"
            for ln in content.strip().splitlines()
            if ln.strip()
        ]
        return {"points": lines[:3]}

    def refine_node(self,state: TopicState)->dict:
        existing = "\n".join(f"- {p}" for p in state["points"])
        prompt = self.refine_prompt.format(topic=state["topic"],existing=existing)
        response = self.llm.invoke(prompt)
        content = self._extract_text(response)
        insights = [
            f"[Refine] {ln.strip()}"
            for ln in content.strip().splitlines()
            if ln.strip()
        ]
        return {
            "points": insights[:len(state["points"])],
            "summary":(
                f"Explored '{state['topic']}' across {len(state['points'])}"
            )
        }

    def _extract_text(self,response) ->str:
        content = response.content
        if isinstance(content,list):
            return " ".join(
                block.get("text","")
                for block in content
                if isinstance(block,dict) and block.get("type") == "text"
            )
        return content