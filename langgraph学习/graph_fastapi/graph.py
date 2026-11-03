from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from langgraph.checkpoint.memory import MemorySaver

class State(TypedDict):
    query: str
    approved: bool


def ask_human(state: State):
    print(f"待执行操作：{state['query']}")
    return state


def run_action(state: State):
    if state["approved"]:
        return {"query": f"已经审批执行:{state['query']}"}
    else:
        return {"query":f"拒绝执行： {state['query']}"}


builder = StateGraph(State)
builder.add_node("human_review",ask_human)
builder.add_node("run_action",run_action)

builder.add_edge(START,"human_review")
builder.add_edge("human_review","run_action")
builder.add_edge("run_action",END)

memory = MemorySaver()
graph = builder.compile(checkpointer=memory,interrupt_before=["human_review"])