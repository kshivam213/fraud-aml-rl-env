from fastapi import FastAPI
from fastapi.responses import JSONResponse

from env import FraudEnv
from models import ActionRequest, ResetResponse, StepResponse, ErrorResponse

app = FastAPI(
    title="Fraud Environment Service",
    description="OpenEnv-style RL environment for fraud detection. "
                "Call /reset to start an episode, then /step to take an action.",
    version="1.0.0",
)

env = FraudEnv()


@app.post(
    "/reset",
    response_model=ResetResponse,
    summary="Reset the environment",
    description="Generates a new random transaction and starts a fresh episode.",
)
def reset():
    state = env.reset()
    return {"state": state}


@app.post(
    "/step",
    response_model=StepResponse,
    responses={400: {"model": ErrorResponse}},
    summary="Take an action",
    description="Submit 'APPROVE' or 'REJECT' for the current transaction. "
                "Returns reward (+1 correct, -1 incorrect) and episode status.",
)
def step(req: ActionRequest):
    result = env.step(req.action)
    if "error" in result:
        return JSONResponse(status_code=400, content=result)
    return result


@app.get("/", summary="Health check")
def root():
    return {"status": "ok", "message": "Fraud Environment Service is running."}
