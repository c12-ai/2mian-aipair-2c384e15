"""
单个失败的测试桩 — 候选人实现后应该变绿。

跑：pytest -v

故意只覆盖 AC1（happy path）。候选人完成后建议自行补：
  - 输入校验失败 → 400
  - LLM 超时 → 结构化错误而不是 500
  - schema 校验失败 → 结构化错误
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_complete_happy_path_returns_structured_data():
    """AC1: 正常 prompt + schema 应返回 ok=true 且 data 符合 schema。"""
    resp = client.post(
        "/v1/complete",
        json={
            "prompt": "提取文本里的人名和年龄: 张三 30 岁",
            "schema_": {"name": "string", "age": "int"},
        },
    )
    assert resp.status_code == 200, resp.text
    body = resp.json()
    assert body["ok"] is True
    assert "data" in body and body["data"] is not None
    # 字段存在性校验 — AC7 要求做结构校验
    assert "name" in body["data"]
    assert "age" in body["data"]
    assert isinstance(body["data"]["age"], int)
