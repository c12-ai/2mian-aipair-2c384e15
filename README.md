# LLM Proxy Service — 面试编码题

构建一个**最小的 LLM 调用代理服务**：限流 + 重试 + 超时 + 结构化输出校验。

> ⏱ 预计时间：30–45 分钟。你可以驱动 AI 编程助手完成，但需要能逐行解释代码。

---

## 你要做什么 (Build Task)

实现一个 HTTP 接口 `POST /v1/complete`，接收用户的 prompt 与一个期望的输出 schema，
然后调用底层 LLM（可以 mock）返回 **结构化后的 JSON**。要求满足下方所有验收点。

调用样例：

```bash
curl -X POST http://localhost:8000/v1/complete \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "提取文本里的人名和年龄: 张三 30 岁",
    "schema": {"name": "string", "age": "int"}
  }'
```

期望返回（示例）：

```json
{ "ok": true, "data": { "name": "张三", "age": 30 } }
```

失败示例（输入非法 / 下游超时 / 校验失败）应返回结构化错误，**不能 500 裸崩**：

```json
{ "ok": false, "error": { "code": "TIMEOUT", "message": "upstream llm timeout" } }
```

---

## 如何运行 (How to Run)

```bash
# 1. 建虚拟环境 & 装依赖
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2. 启动服务
uvicorn app.main:app --reload --port 8000

# 3. 跑测试（一开始应该是 FAIL — 这正是你要修复的）
pytest -v
```

如果要接真实 OpenAI，可复制 `.env.example` 为 `.env` 并填 `OPENAI_API_KEY`。
若不填，请在 `app/llm_client.py` 中用 mock / stub 实现也可以。

---

## 验收清单 (Acceptance Criteria)

请在提交前自检：

- [ ] **AC1 核心跑通**：给一个正常 prompt，端到端返回结构化结果。
- [ ] **AC2 可跑接口 / CLI**：README 命令一行启动；`curl` 或 `pytest` 能验证。
- [ ] **AC3 输入校验**：缺字段 / 字段类型错 / prompt 超长 → 返回明确 4xx 错误，不崩。
- [ ] **AC4 错误路径**：下游 LLM/网络抛错时捕获，返回结构化错误而不是裸 stacktrace。
- [ ] **AC5 超时**：对 LLM 调用设置超时（默认 5s 可调），慢依赖不能拖死服务。
- [ ] **AC6 边界 / 空结果**：空 prompt、LLM 返回空、零结果 → 有明确行为，不抛裸异常。
- [ ] **AC7 产出校验**：LLM 原始返回必须用 Pydantic / JSON Schema 校验后再返回给用户。
- [ ] **AC8 能解释**：能讲清每个关键判断（为什么这么搭、拒过 agent 什么），并能逐行读懂代码。

加分项（如有时间）：
- 简单的进程内 token bucket 限流 (per-IP)
- 指数退避重试（区分可重试 vs 不可重试错误）
- 一条 `/healthz` 健康检查

---

## 目录结构

```
.
├── README.md
├── requirements.txt
├── .env.example
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI 入口 + 路由 (TODO)
│   ├── schemas.py       # Pydantic 请求/响应模型 (TODO)
│   └── llm_client.py    # LLM 调用封装 (TODO: 超时/重试/校验)
└── tests/
    └── test_proxy.py    # 一个失败的测试桩，等你实现
```

打开 `app/main.py` 从 `TODO` 开始。
