import copy
import json

from .llm import OpenAICompatibleLLM


class Agent:
    step_prompt = """{prompt}"""

    def __init__(self, model_id="qwen3-max"):
        self.llm = OpenAICompatibleLLM(model_id=model_id)

    def __call__(self, prompt):
        response = self.llm.generate_response(prompt)
        return response

    def set_step_prompt(self, prompt):
        self.step_prompt = prompt

    def step(self, **kwargs):
        step_prompt = self.prompt_format(self.step_prompt, **kwargs)
        response = ""
        for _ in range(3):
            try:
                response = self(step_prompt)
                response = self.post_process(response)
                break
            except Exception as e:
                print(f"error:{e}")
                continue
        return response

    def post_process(self, response):
        return response

    def prompt_format(self, prompt, **kwargs):
        prompt_ = copy.deepcopy(prompt)
        for k in kwargs.keys():
            rep = "{" + k + "}"
            prompt_ = prompt_.replace(rep, str(kwargs[k]))
        return prompt_


class JsonAgent(Agent):
    def __init__(self,model_id="xxx",keys=None):
        super().__init__(model_id)
        self.keys = keys

    def post_process(self,response):
        result = json.loads(response)
        if not self.keys:
            return result
        return self.keys(**result)


class MCPAgent(Agent):
    def step(self,**kwargs):
        try:
            step_prompt = self.step_prompt.format(**kwargs)
        except Exception as e:
            step_prompt = self.step_prompt

        for _ in range(3):
            try:
                response = "todo"
                response = self.post_process(response)
                if response is None:
                    raise Exception("MCP 结果不正确")
                return response
            except Exception as e:
                print(f"mcp错误：{e}")
                continue
        return None
    def post_process(self,response):
        if response.status_code == 200:
            response = json.loads(response.output.text)
            return response
        else:
            print(f"mcp 调用失败: {response}")
            return None

class WebSearchAgent(MCPAgent):
    pass