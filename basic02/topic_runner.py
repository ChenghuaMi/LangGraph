from graph import TopicGraph

class TopicRunner:
    def __init__(self):
        self.topic_graph = TopicGraph()
        self.app = self.topic_graph.get_compiled_graph()

    def save_figure(self):
        self.topic_graph.save_figure()

    def run(self,topic: str) ->dict:
        return self.app.invoke({"topic":topic})

    def format_output(self,result: dict)->str:
        lines = [f"topic:{result['topic']}","-"*60,""]
        lines.append("Points collected...")
        for i,point in enumerate(result["points"],1):
            lines.append(f"{i}. {point}")

        lines.append("")
        lines.append(f"summary: {result['summary']}")
        return "\n".join(lines)

if __name__ == "__main__":
    runner = TopicRunner()
    runner.save_figure()
    topics=["机器学习","气候变化"]
    for topic in topics:
        print()
        result = runner.run(topic)
        print(runner.format_output(result))
        print("=" * 60)