"""
FastAPI 入口。

启动：uvicorn app.main:app --reload --port 8000

候选人 TODO（按验收清单逐项）：
  - AC1: 实现 POST /v1/complete，调用 llm_client.call_llm 并返回结构化结果
  - AC3: 用 Pydantic 校验入参；prompt 超长 (>MAX_PROMPT_CHARS) 时返回 4xx
  - AC4: 捕获 LLMError，映射成 {ok: false, error: {...}}
  - AC5: 路由层兜底超时（asyncio.wait_for）
  - AC6: 空 prompt / 空结果时的行为要有明确返回，而不是 500
  - 加分: 实现 token bucket 限流 + /healthz
"""

from fastapi import FastAPI, HTTPException

from app.schemas import CompleteRequest, CompleteResponse

app = FastAPI(title="LLM Proxy (Interview Scaffold)")


@app.post("/v1/complete", response_model=CompleteResponse)
async def complete(req: CompleteRequest) -> CompleteResponse:
    # TODO: 校验 prompt 非空 / 长度上限 (AC3, AC6)
    # TODO: 调 llm_client.call_llm，带超时 (AC1, AC5)
    # TODO: 捕获 LLMError，返回结构化错误 (AC4)
    # TODO: 对返回做 schema 校验后再传给客户端 (AC7)
    raise HTTPException(status_code=501, detail="not implemented — start here")
