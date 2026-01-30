from fastapi import FastAPI
from app.agent.agent_manager import AgentManager

app = FastAPI()
agent = AgentManager()  # Your stateful agent

@app.get("/health-assistant")
def ask_question(question: str):
    response = agent.ask(question)
    return {"response": response}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
