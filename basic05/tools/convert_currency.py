import os
from typing import Type, Any
from langchain_core.tools import BaseTool
from pydantic import BaseModel

_PROMPTS_DIR=os.path.join(os.path.dirname(__file__),"prompts")

_RATES_TO_USD: dict[str,float] = {
    "USD": 1,
    "ERU": 1.2
}

def _load_prompt(filename:str) ->str:
    with open(os.path.join(_PROMPTS_DIR,filename),"r") as f:
        return f.read()

class ConvertCurrencyInput(BaseModel):
    amount: float
    from_currency: str
    to_currency: str

class ConvertCurrencyTool(BaseTool):
    name: str="convert_currency"
    description: str=_load_prompt("convert_currency.txt")
    args_schema: Type[BaseModel] = ConvertCurrencyInput

    def _run(self, amount: float,from_currency: str,to_currency: str) -> str:
        return "ConvertCurrencyTool--_run"

    async def _arun(self,amount: float,from_currency:str,to_currency: str)->str:
        return "ConvertCurrencyTool-_arun"