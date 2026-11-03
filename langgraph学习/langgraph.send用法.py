from langgraph.graph import StateGraph,START,END
from langgraph.types import Send
from typing import TypedDict,Annotated
import operator

class State(TypedDict):
    numbers: Annotated[list,operator.add]
    total: int

class SubState(TypedDict):
    num: int


def dispatch(state: State):
    print(f"dispatch: {state}")
    return [
        Send("w",{"num": n}) for n in [1,2,3]
    ]
def work(state: SubState):
    return {
        "numbers": [state["num"] * 10]
    }

def summary(state: State):
    return {
        "total": sum(state["numbers"])
    }

builder = StateGraph(State)

builder.add_node("w",work)
builder.add_node("s",summary)

builder.add_conditional_edges(
    START,
    dispatch,
    ["w"]
)
builder.add_edge("w","s")
builder.add_edge("s",END)

graph = builder.compile()

print(graph.invoke({}))