from graph import QAGraph

class QARunner:
    def __init__(self):
        self.qa_graph = QAGraph()
        self.app = self.qa_graph.get_compiled_graph()

    def save_figure(self):
        self.qa_graph.save_figure()

    def run(self,question: str) ->str:
        result = self.app.invoke({"question": question})
        return result["answer"]

if __name__ == "__main__":
    runner = QARunner()
    runner.save_figure()
    questions = [
        "用一句话说明什么是 LangGraph？",
        "LangGraph 中节点（node）与边（edge）的区别是什么？",
        "为什么 LangGraph 需要状态（state）？"
    ]
    for i,question in enumerate(questions,1):
        print(f"\n [{i}] {question}")
        print(runner.run(question))