from langgraph.graph import START,END,StateGraph
from langgraph.checkpoint.memory import MemorySaver
from typing import TypedDict

class State(TypedDict):
    msg: str

def chat_node(state:State):
    return {"msg": state["msg"]}

memory = MemorySaver()

builder = StateGraph(State)
builder.add_node("chat",chat_node)
builder.add_edge(START,"chat")
builder.add_edge("chat",END)

graph = builder.compile(checkpointer=memory)
cfg = {"configurable":{"thread_id":"001"}}
cf2 = {"configurable": {"thread_id": "002"}}
result = graph.invoke({"msg":"word看01"},config=cfg)
print(result)
result = graph.invoke({"msg":"word002"},config=cfg)
print(result)

result = graph.invoke({"msg":"xxxx"},config=cf2)
print("=====")
print(result)
