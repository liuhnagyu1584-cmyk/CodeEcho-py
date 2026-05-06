# CodeEcho-py

基于 DeepSeek 大模型的代码注释生成服务，输入前端代码自动添加规范的中文注释。

前端仓库：[CodeEcho](https://github.com/liuhnagyu1584-cmyk/CodeEcho)

## 项目结构

```
CodeEcho-py/
├── main.py                    # 启动入口
├── requirements.txt           # 项目依赖
├── .env                       # 环境变量（需自行创建）
├── config/
│   └── settings.py            # 配置项
├── app/
│   ├── main.py                # FastAPI 应用工厂 & CORS 中间件
│   ├── api/
│   │   └── routes.py          # POST /api/generate-comment
│   ├── models/
│   │   └── schemas.py         # 请求/响应模型
│   ├── services/
│   │   └── llm_service.py     # LLM API 调用逻辑
│   └── utils/
│       └── helpers.py         # 工具函数
```

## 环境要求

- Python >= 3.11

## 本地启动

```bash
# 1. 创建虚拟环境
python -m venv venv

# 2. 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 配置环境变量
cp .env.example .env   # 若无 .env.example，手动创建 .env 并填入 DEEPSEEK_API_KEY

# 5. 启动服务
python main.py
```

服务启动后访问：

- API 接口: `http://127.0.0.1:8000/api/generate-comment`
- 交互文档: `http://127.0.0.1:8000/docs`

## API 接口

### 生成代码注释

**POST** `/api/generate-comment`

请求体：

```json
{
    "code": "function add(a, b) { return a + b; }",
    "code_type": "javascript"
}
```

`code_type` 支持以下值：`typescript`, `javascript`, `react`, `vue`, `html`, `css`

响应体：

```json
{
    "code": 200,
    "message": "生成成功",
    "data": "// 加法函数\nfunction add(a, b) { return a + b; }"
}
```

## 环境变量

| 变量名 | 必填 | 说明 |
|--------|------|------|
| `DEEPSEEK_API_KEY` | 是 | DeepSeek API 密钥 |

## 技术栈

- **FastAPI** — Web 框架
- **Uvicorn** — ASGI 服务器
- **OpenAI SDK** — 兼容调用 DeepSeek API
- **Pydantic v2** — 数据校验
