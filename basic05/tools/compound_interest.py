import os
from typing import Type, Any

from langchain_core.tools import BaseTool
from pydantic import BaseModel

_PROMPTS_DIR=os.path.join(os.path.dirname(__file__),"prompts")

def _load_prompt(filename: str) ->str:
    with open(os.path.join(_PROMPTS_DIR,filename),"r") as f:
        return f.read().strip()


class CompoundInterestInput(BaseModel):
    principal: float
    annual_rate_pct: float
    years: int

class CompoundInterestTool(BaseTool):
    name: str = "compound_interest"
    description: str = _load_prompt("compound_interest.text")
    args_schema: Type[BaseModel] = CompoundInterestInput

    def _run(self,principal:float,annual_rate_pct:float,years:int) ->str:
        return "CompoundInterestTool----run"

    async def _arun(self, *args: Any, **kwargs: Any) -> str:
        return "CompoundInterestTool----arun"

