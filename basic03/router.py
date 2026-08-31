from typing import Literal

from state import SupportState

def router_by_category(state: SupportState) ->Literal["billing_support","technical_support","general_support"]:
    mapping = {
        "billing": "billing_support",
        "technical":"technical_support",
        "general": "general_support"
    }
    return mapping.get(state["category"],"general_support")