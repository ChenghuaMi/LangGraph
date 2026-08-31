import operator

from typing import Annotated,TypedDict

class TopicState(TypedDict):
    topic: str
    points: Annotated[list[str],operator.add]
    summary: str