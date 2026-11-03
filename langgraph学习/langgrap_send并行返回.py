from langgraph.graph import StateGraph,START,END
from langgraph.types import Send
from typing import TypedDict,Annotated
import operator

class State(TypedDict):
    items: Annotated[list,operator.add]
    enough: bool

class SubState(TypedDict):
    item: str

def router(state: State):
    if state["enough"]:
        return ["end_node"]
    else:
        return [
            Send("sub_task",{"item": item}) for item in ["a1","a2"]
        ]

def sub_task(state: SubState):
    return {
        "items": [state["item"]]
    }
def end_node(state:State):
    print(f"收到结果集：{state['items']}")
    return {}

builder = StateGraph(State)
builder.add_conditional_edges(
    START,
    router,
    ["end_node","sub_task"]
)
builder.add_node("sub_task",sub_task)
builder.add_node("end_node",end_node)
builder.add_edge("sub_task",END)
builder.add_edge("end_node",END)

graph = builder.compile()
graph.invoke({"items":["xxx"],"enough":True})
graph.invoke({"items":[],"enough":False})