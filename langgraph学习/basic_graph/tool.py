from datetime import datetime
from typing import Any,Dict,List
from langchain_core.messages import AnyMessage,AIMessage,HumanMessage


def get_current_date():
    return datetime.now().strftime("% B % d, % Y")

def get_research_topic(messages:List[AnyMessage])->str:
    if len(messages) == 1:
        research_topic = messages[-1].content
    else:
        research_topic=""
        for message in messages:
            if isinstance(message,HumanMessage):
                research_topic += f"user: {message.content}"
            elif isinstance(message,AIMessage):
                research_topic += f"Assistant: {message.content}"
    return research_topic