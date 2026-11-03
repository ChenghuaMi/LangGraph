from langgraph.graph import START,END,StateGraph
from typing import TypedDict


class State(TypedDict):
    content: str


def node_a(state:State):
    return {
        "content": state["content"] + "run node a "
    }


def node_b(state:State):
    return {
        "content": state["content"] + "run node b "
    }

builder = StateGraph(State)
builder.add_node("A",node_a)
builder.add_node("B",node_b)
builder.add_edge(START,"A")
builder.add_edge("A","B")
builder.add_edge("B",END)
graph = builder.compile()
rs = graph.invoke({"content": "hello"})
print(rs)

