from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from agents.main_agent import Agent
from guardrails.safety import validate_input, validate_output
from observability.monitoring import process_request
from error_handling.handler import retry

app = FastAPI()
agent = Agent()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
@process_request()
async def chat_endpoint(request: Request, chat_request: ChatRequest):
    try:
        validated_input = validate_input(chat_request.message)
        if "Error:" in validated_input:
            raise HTTPException(status_code=400, detail=validated_input)

        @retry
        def run_agent(message: str) -> str:
            return agent.run(message)

        agent_response = run_agent(validated_input)
        validated_output = validate_output(agent_response)

        if "Error:" in validated_output:
            raise HTTPException(status_code=500, detail=validated_output)

        return ChatResponse(response=validated_output)

    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn, os, socket
    def _port_free(p):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.3)
            return s.connect_ex(("127.0.0.1", p)) != 0
    port = int(os.environ.get("PORT", 8081))
    while not _port_free(port):
        print(f"Port {port} is already in use.")
        try:
            ans = input(f"Try port {port + 1} instead? [Y/n]: ").strip().lower()
        except EOFError:
            ans = "y"
        if ans in ("", "y", "yes"):
            port += 1
        else:
            print("Exiting. Free the port and try again.")
            raise SystemExit(1)
    print(f"Starting server on http://0.0.0.0:{port}")
    uvicorn.run(app, host="0.0.0.0", port=port)