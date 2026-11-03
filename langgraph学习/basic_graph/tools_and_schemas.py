from typing import List
from pydantic import BaseModel,Field

class SearchQueryList(BaseModel):
    query: List[str] =Field(
        description="web 搜索列表"
    )
    rationale: str = Field(
        description="简要解释为什么这些问题与研究主题相关"
    )

class Reflection(BaseModel):
    is_sufficient: bool = Field(
        description="提供的概要是否足以回复用户问题"
    )
    knowledge_gap: str=Field(
        description="描述哪些信息缺失或需要澄清"
    )
    follow_up_queries: List[str] = Field(
        description="解决知识差距的后续查询列表"
    )