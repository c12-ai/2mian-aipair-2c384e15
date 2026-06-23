"""
请求 / 响应数据模型。

TODO (AC3, AC7):
  - 完善 CompleteRequest：加上字段长度、类型约束；schema 字段如何描述用户期望的产出？
  - 完善 CompleteResponse / ErrorResponse：决定错误码的离散值 (TIMEOUT / VALIDATION / UPSTREAM ...).
  - 给 LLM 原始返回设计一个独立的 LLMRawOutput 模型，做结构校验后再转给客户端。
"""

from typing import Any, Optional
from pydantic import BaseModel


class CompleteRequest(BaseModel):
    prompt: str
    # TODO: 让用户传入期望的输出 schema（最简单：{字段名: 类型字符串}）
    schema_: dict[str, str] | None = None  # 注意字段名避开 BaseModel.schema


class CompleteResponse(BaseModel):
    ok: bool
    data: Optional[Any] = None
    error: Optional[dict] = None
