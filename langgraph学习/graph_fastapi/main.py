import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from graph import graph

app = FastAPI(title="FastApi+LangGraph")


class GraphRequest(BaseModel):
    thread_id: str
    query: str | None = None
    approved: bool | None = None

@app.post("/graph/run")
async def run_graph(req: GraphRequest):
    cfg = {"configurable":{"thread_id":req.thread_id}}
    snap = graph.get_state(cfg)
    if snap.next:
        print("222:x")
        if req.approved is not None:
            graph.update_state(cfg,{"approved": req.approved})
        res= graph.invoke(None,config=cfg)
    else:
        res = graph.invoke({"query":req.query},config=cfg)
        print("xxx1")

    return {
        "code": 0,
        "data": res,
        "next_node": snap.next
    }

if __name__ == "__main__":
    uvicorn.run("main:app", port=8002)
