import os
from langgraph.graph import END,START,StateGraph

from nodes import QANodes
from state import QAState

FIGURE_DIR=os.path.join(os.path.dirname(__file__),"figure")

class QAGraph:
    def __init__(self):
        self.nodes = QANodes()
        self.compiled_graph=self._build()


    def _build(self):
        graph = StateGraph(QAState)
        graph.add_node("answer",self.nodes.answer_node)
        graph.add_edge(START,"answer")
        graph.add_edge("answer",END)
        return graph.compile()

    def save_figure(self):
        os.makedirs(FIGURE_DIR,exist_ok=True)
        mermaid_str = self.compiled_graph.get_graph().draw_mermaid()
        mmd_path = os.path.join(FIGURE_DIR,"graph.mmd")
        with open(mmd_path,"w") as f:
            f.write(mermaid_str)
        png_bytes = self.compiled_graph.get_graph().draw_mermaid_png()
        png_path=os.path.join(FIGURE_DIR,"graph.png")
        with open(png_path,"wb") as f:
            f.write(png_bytes)


    def get_compiled_graph(self):
        return self.compiled_graph
