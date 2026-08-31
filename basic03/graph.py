import os

from langgraph.graph import START,END,StateGraph

from nodes import SupportNodes
from state import SupportState
from router import router_by_category

FIGURE_DIR=os.path.join(os.path.dirname(__file__),"figure")

class SupportGraph:
    def __init__(self):
        self.nodes = SupportNodes()
        self.compiled_graph=self._build()

    def _build(self):
        graph = StateGraph(SupportState)
        graph.add_node("classify",self.nodes.classify_node)
        graph.add_node("billing_support",self.nodes.billing_node)
        graph.add_node("technical_support",self.nodes.technical_node)
        graph.add_node("general_support",self.nodes.general_node)
        graph.add_edge(START,"classify")
        graph.add_conditional_edges(
            "classify",
            router_by_category,
            {
                "billing_support": "billing_support",
                "technical_support": "technical_support",
                "general_support": "general_support"
            }
        )
        graph.add_edge("billing_support",END)
        graph.add_edge("technical_support",END)
        graph.add_edge("general_support",END)
        return graph.compile()

    def save_figure(self):
        os.makedirs(FIGURE_DIR,exist_ok=True)
        mermaid_str = self.compiled_graph.get_graph().draw_mermaid()
        mmd_path = os.path.join(FIGURE_DIR,"graph.mmd")
        with open(mmd_path, "w", encoding="utf-8") as f:
            f.write(mermaid_str)

        png_bytes = self.compiled_graph.get_graph().draw_mermaid_png()
        png_path = os.path.join(FIGURE_DIR,"graph.png")
        with open(png_path, "wb") as f:
            f.write(png_bytes)

    def get_compiled_graph(self):
        return self.compiled_graph
