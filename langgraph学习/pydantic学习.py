from pydantic import BaseModel,Field
from typing import Optional, Callable


class User(BaseModel):
    name: str
    age: int = Field(description="年龄必须为数字")


class check_user:
    def __init__(self, output: Optional[Callable] = None):
        self.output = output

    def post_process(self,response):
        if self.output is None:
            return response
        else:
            try:
                res = self.output(**response)
                print(f"res: {res}")
            except Exception as e:
                print(f"get error: {e}")

if __name__ == "__main__":
    resp = {"name":"zs","age":"啊啊啊"}
    uu = User(name="zs",age="10")
    print(uu.model_json_schema())
    """
    {'properties': {'name': {'title': 'Name', 'type': 'string'}, 'age': {'description': '年龄必须为数字', 'title': 'Age', 'type': 'integer'}}, 'required': ['name', 'age'], 'title': 'User', 'type': 'object'}
    """
    # print(type(uu.age))
    ck = check_user(User)
    ck.post_process(resp)