from langchain_core.messages import HumanMessage
from graph import StudyBuddyGraph

class StudyRunner:
    def __init__(self,checkpointer=None):
        self.study_graph = StudyBuddyGraph(checkpointer=checkpointer)
        self.app = self.study_graph.get_compiled_graph()

    def save_figure(self):
        self.study_graph.save_figure()

    def chat(self,message: str,thread_id: str)->str:
        config = {"configurable":{"thread_id":thread_id}}
        result = self.app.invoke(
            {"messages": [HumanMessage(content=message)]},
            config=config
        )
        content = result["messages"][-1].content
        if isinstance(content,list):
            return " ".join(
                block.get("text","")
                for block in content
                if isinstance(block,dict) and block.get("type") == "text"
            )
        return content

    def stream_chat(self,message: str,thread_id: str):
        config = {"configurable": {"thread_id":thread_id}}
        for chunk,_ in self.app.stream(
                {"messages":[HumanMessage(content=message)]},
                config=config,
                stream_mode="messages"
        ):
            if not hasattr(chunk,"content"):
                continue
            content = chunk.content
            if isinstance(content,str) and content:
                yield content

            elif isinstance(content,list):
                for block in content:
                    if isinstance(block,dict) and block.get("type") == "text":
                        text = block.get("text","")
                        if text:
                            yield text

    def get_history(self,thread_id: str) ->list:
        config = {"configurable": {"thread_id": thread_id}}
        state=self.app.get_state(config)
        return state.values.get("messages",[])

    def get_history_snapshots(self,thread_id: str)->list:
        config = {"configurable":{"thread_id":thread_id}}
        return list(self.app.get_state_history(config))

if __name__ == "__main__":
    runner = StudyRunner()
    runner.save_figure()
    alice_thread = "alice-0001"
    alice_questions = [
        "你能给我讲解一下递归吗？我完全是个新手。",
        "听懂了！能给我看一段Python代码示例吗？",
        "递归和普通的for循环有什么区别？",
    ]
    for question in alice_questions:
        print(f"alice: {question}")
        reply = runner.chat(question,alice_thread)
        print(f"reply: \n {reply}")
        print("=" * 60)
    print("xxxx")
    bob_thread = "bob-002"
    reply=runner.chat("什么是 Python 列表推导式？",bob_thread)
    print(f"bob reply: {reply}")
    print("--" * 60)
    follow_up="你能提醒我一下吗——之前讲解递归的时候你用的是什么类比？"
    reply = runner.chat(follow_up,alice_thread)
    print(f"xxx study buddy: \n",{reply})

    print("history...")
    history = runner.get_history(alice_thread)
    print(f"get history: {history}")
    print()
    for i,msg in enumerate(history,1):
        role = type(msg).__name__
        content = msg.content
        if isinstance(content,list):
            content="".join(
                b.get("text","") for b in content
                if isinstance(b,dict) and b.get("type") == "text"
            )
        preview = content[:80].replace("\n"," ")
        print(f"[{i}] {role}: {preview}...")
