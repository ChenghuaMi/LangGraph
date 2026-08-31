import os
from langgraph.graph import START,END,StateGraph

from nodes import TopicNodes
from state import TopicState

FIGURE_DIR=os.path.join(os.path.dirname(__file__),"figure")

class TopicGraph:
    def __init__(self):
        self.nodes = TopicNodes()
        self.compiled_graph = self._build()

    def _build(self):
        graph = StateGraph(TopicState)
        graph.add_node("expand",self.nodes.expand_node)
        graph.add_node("refine",self.nodes.refine_node)
        graph.add_edge(START,"expand")
        graph.add_edge("expand","refine")
        graph.add_edge("refine",END)
        return graph.compile()

    def save_figure(self):
        os.makedirs(FIGURE_DIR,exist_ok=True)
        mermaid_str = self.compiled_graph.get_graph().draw_mermaid()
        mmd_path = os.path.join(FIGURE_DIR,"graph.mmd")
        with open(mmd_path,"w") as f:
            f.write(mermaid_str)
        png_bytes = self.compiled_graph.get_graph().draw_mermaid_png()
        png_path = os.path.join(FIGURE_DIR,"graph.png")
        with open(png_path,"wb") as f:
            f.write(png_bytes)

    def get_compiled_graph(self):
        return self.compiled_graph