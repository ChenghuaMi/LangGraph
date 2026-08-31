from langchain_core.messages import HumanMessage
from graph import FinanceGraph

class FinanceRunner:
    def __init__(self):
        self.finance_graph = FinanceGraph()
        self.app = self.finance_graph.get_compiled_graph()

    def save_figure(self):
        self.finance_graph.save_figure()

    def chat(self,message: str)->str:
        result = self.app.invoke({"messages":[HumanMessage(content=message)]})
        content = result["messages"][-1].content
        return content