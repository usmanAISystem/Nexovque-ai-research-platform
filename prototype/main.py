from fastapi import FastAPI
from planner import get_plan

app = FastAPI()

@app.post("/planner/test")
def test_planner(question: str):
    result = get_plan(question)
    return {"question": question, "plan": result}
