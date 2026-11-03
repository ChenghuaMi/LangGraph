import json

from .state import OverallState, QueryGenerationState, ReflectionState, WebSearchState
from .tools_and_schemas import Reflection, SearchQueryList
from .tools_and_schemas import SearchQueryList
from .tool import get_current_date, get_research_topic
from langchain_core.messages import AIMessage

from .base_agent import JsonAgent, WebSearchAgent, Agent
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

GENERATE_SEARCH_NODE = "generate_search"
WEB_SEARCH_NODE = "web_search"
CRITIQUE_NODE = "critique"
FINAL_ANSWER_NODE = "final_answer"


def generate_search(state: OverallState) -> QueryGenerationState:
    if state.get("initial_search_query_count") is None:
        state["initial_search_query_count"] = 1

    agent = JsonAgent(model_id="qwen3", keys=SearchQueryList)
    agent.set_step_prompt("prompt....")
    result = agent.step(
        current_data=get_current_date(),
        research_topic=get_research_topic(state["messages"]),
        number_queries=state["initial_search_query_count"]
    )
    return {"search_query": result.query}


def send_to_web_search(state: QueryGenerationState):
    return [
        Send(WEB_SEARCH_NODE, {"search_query": search_query, "id": int(idx)})
        for idx, search_query in enumerate(state["search_query"])
    ]


def web_search(state: WebSearchState) -> OverallState:
    web_searcher = WebSearchAgent()
    response = web_searcher.step(prompt=state["search_query"], count=10)
    if not response or response is None:
        return {
            "sources_gathered": [],
            "search_query": [state["search_query"]],
            "web_search_result": [f"未找到"]
        }
    sources_gathered = [{"short_url": "short", "value": item["url"], "label": item["title"]} for item in response]
    web_search_result = [{"snippet": item["snippet"], "title": item["title"], "url": "short_url"} for item in response]
    web_search_result = json.dumps(web_search_result, ensure_ascii=False, indent=4)
    agent = Agent(model_id="qwen")
    agent.set_step_prompt("web_search_prompt")
    modified_text = agent.step(query=state["search_query"], current_date=get_current_date(),
                               web_search_result=web_search_result)
    return {
        "sources_gathered": sources_gathered,
        "search_query": [state["search_query"]],
        "web_search_result": [modified_text]
    }

def critique(state: OverallState)->ReflectionState:
    state["research_loop_count"] = state.get("research_loop_count",0) + 1
    reasoning_model = state.get("reasoning_model","xxxxx")
    agent = JsonAgent(model_id=reasoning_model,keys=Reflection)
    agent.set_step_prompt("reflection_instructions")
    result = agent.step(
        current_date=get_current_date(),
        number_queries=state["initial_search_query_count"],
        research_topic=get_research_topic(state["messages"]),
        summaries="\n\n".join(state["web_search_result"])
    )
    return {
        "is_sufficient": result.is_sufficient,
        "knowledge_gap": result.knowledge_gap,
        "follow_up_queries": result.follow_up_queries,
        "research_loop_count": state["research_loop_count"],
        "number_of_ran_queries": len(state["search_query"]),
        "max_research_loops": state.get("max_research_loops",5)
    }

def route_evaluate(
        state: ReflectionState
)->OverallState:
    max_research_loops = state.get("max_research_loops")
    if state["is_sufficient"] or state["research_loop_count"] >= max_research_loops:
        return FINAL_ANSWER_NODE
    else:
        return [
            Send(
                WEB_SEARCH_NODE,
                {
                    "search_query": follow_up_query,
                    "id": state["number_of_ran_queries"] + int(idx)
                }
            )
            for idx,follow_up_query in enumerate(state["follow_up_queries"])
        ]


def final_answer(state: OverallState):
    reasoning_model = state.get("reasoning_model") or "qwen-max"
    agent = Agent(model_id=reasoning_model)
    agent.set_step_prompt("answer_instructions")
    content = agent.step(
        current_date=get_current_date(),
        research_topic=get_research_topic(state["messages"]),
        summaries="\n\n".join(state["web_search_result"])
    )
    return {
        "messages": [AIMessage(content=content)]
    }

builder = StateGraph(OverallState)
builder.add_node(GENERATE_SEARCH_NODE,generate_search)
builder.add_node(WEB_SEARCH_NODE,web_search)
builder.add_node(CRITIQUE_NODE,critique)
builder.add_node(FINAL_ANSWER_NODE,final_answer)
builder.add_edge(START,GENERATE_SEARCH_NODE)
builder.add_conditional_edges(
    GENERATE_SEARCH_NODE,
    send_to_web_search,
    [WEB_SEARCH_NODE]
)
builder.add_edge(WEB_SEARCH_NODE,CRITIQUE_NODE)
builder.add_conditional_edges(
    CRITIQUE_NODE,
    route_evaluate,
    [WEB_SEARCH_NODE,FINAL_ANSWER_NODE]
)
builder.add_edge(FINAL_ANSWER_NODE,END)
graph = builder.compile(name="research-agent")