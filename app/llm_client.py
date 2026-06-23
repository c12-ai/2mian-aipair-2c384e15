"""
LLM 调用封装。

候选人需要在这里完成：
  - AC4 错误路径：捕获 httpx / openai 抛出的异常，转成结构化错误
  - AC5 超时：所有外部调用必须有 timeout（参考 LLM_TIMEOUT_SECONDS 环境变量）
  - AC7 产出校验：LLM 返回的 JSON 字符串必须用 Pydantic 或 json.loads + 校验后再使用，
                  不要裸取 resp["choices"][0]["message"]["content"]
  - 加分：指数退避重试，区分可重试 (5xx / timeout) 与不可重试 (4xx / 校验失败)
"""

import os


class LLMError(Exception):
    """LLM 调用失败时抛出（候选人可以细化子类：TimeoutError / UpstreamError / SchemaError）"""

    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(f"[{code}] {message}")


async def call_llm(prompt: str, expected_schema: dict | None = None) -> dict:
    """
    调用 LLM，返回符合 expected_schema 的 dict。

    TODO:
      1. 如果有 OPENAI_API_KEY，使用 openai / httpx 调真实接口；否则用 mock 返回。
      2. 加超时（os.getenv("LLM_TIMEOUT_SECONDS", 5)）。
      3. 调用失败 → raise LLMError("UPSTREAM" / "TIMEOUT" / ...).
      4. 解析 LLM 返回的 JSON，按 expected_schema 校验字段存在与类型。
    """
    raise NotImplementedError("TODO: implement LLM call with timeout + retry + schema validation")
