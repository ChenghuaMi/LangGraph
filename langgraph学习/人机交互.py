from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

class State(TypedDict):
    query: str
    approved: bool

def ask_human(state: State):
    print("\n==== 需要人工审批 ====")
    print(f"待执行操作：{state['query']}")
    return state

def run_action(state: State):
    if state["approved"]:
        return {"query": f"【已审批执行】{state['query']}"}
    else:
        return {"query": f"【拒绝执行】{state['query']}"}

builder = StateGraph(State)
builder.add_node("human_review", ask_human)
builder.add_node("action", run_action)

builder.add_edge(START, "human_review")
builder.add_edge("human_review", "action")
builder.add_edge("action", END)

memory = MemorySaver()
# interrupt_before：进入 human_review 之前暂停
graph = builder.compile(checkpointer=memory, interrupt_before=["human_review"])

cfg = {"configurable": {"thread_id": "audit_01"}}
# 启动，走到断点暂停

graph.invoke({"query": "删除数据表test"}, config=cfg)
snap = graph.get_state(config=cfg)
if snap.next:
    user_input = input("是否批准：yes/no").strip()
    graph.update_state(cfg,{"approved": user_input == "yes"})
    res = graph.invoke(None,config=cfg)
    print(res)
# 人工输入审批结果，更新状态继续跑
# graph.update_state(cfg, {"approved": True})

# res = graph.invoke(None, config=cfg)
# print(res)
