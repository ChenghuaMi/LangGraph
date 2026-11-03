from dataclasses import dataclass,field
from typing import List
@dataclass(kw_only=True)
class User:
    name: str
    tags: List[str] = field(default_factory=list)
    age: int = field(default=10)



u = User(name="zs")
print(u)

print(u == User(name="zs",age=10))