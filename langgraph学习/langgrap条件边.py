from langgraph.graph import START,END,StateGraph
from typing import TypedDict

class State(TypedDict):
    count: int

def add(state: State):
    return {"count": state["count"] + 1}

def judge(state: State):
    if state["count"] < 5:
        return "loop"
    else:
        return "exit"

builder = StateGraph(State)
builder.add_node("add",add)
builder.add_edge(START,"add")
builder.add_conditional_edges(
    source="add",
    path=judge,
    path_map={
        "loop":"add",
        "exit":END
    }
)
graph = builder.compile()
result = graph.invoke({"count":1})
print(result)

graph = builder.compile()