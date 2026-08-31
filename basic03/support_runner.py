from graph import SupportGraph

class SupportRunner:
    def __init__(self):
        self.support_graph = SupportGraph()

        self.app = self.support_graph.get_compiled_graph()

    def save_figure(self):
        self.support_graph.save_figure()

    def run(self,message: str)->dict:
        return self.app.invoke({"message":message})

    def format_output(self,result:dict)->str:
        lines = [
            f"message:{result['message']}",
            f"category: {result['category'].upper()}",
            "-" * 60,
            f"response: \n{result['response']}"
        ]
        return "\n".join(lines)

if __name__ == "__main__":
    runner = SupportRunner()
    print("\n" + "="*60)
    runner.save_figure()
    messages = [
        "我这个月订阅被重复扣费了两次。",
        "我每次尝试上传文件，应用就不断崩溃。",
        "你们的客服工作时间是多少？",
    ]
    for message in messages:
        print()
        result = runner.run(message)
        print(runner.format_output(result))
        print("---"*60)