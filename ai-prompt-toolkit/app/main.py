from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .evaluator import evaluate_prompt
import logging
import os

app = FastAPI(title="AI Prompt Toolkit", version="0.1.0")
logger = logging.getLogger("uvicorn.error")

class PromptRequest(BaseModel):
    prompt: str
    metadata: dict = {}

class EvalResponse(BaseModel):
    score: float
    tokens: int
    meta: dict = {}

@app.post("/v1/prompt/eval", response_model=EvalResponse)
def eval_prompt(req: PromptRequest):
    if not req.prompt or not isinstance(req.prompt, str):
        raise HTTPException(status_code=400, detail="prompt must be a non-empty string")
    result = evaluate_prompt(req.prompt, req.metadata)
    logger.info("Evaluated prompt: tokens=%s score=%s", result['tokens'], result['score'])
    return EvalResponse(score=result['score'], tokens=result['tokens'], meta=result.get('meta', {}))
