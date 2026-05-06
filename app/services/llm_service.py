import openai
from config.settings import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DEFAULT_MODEL

SYSTEM_PROMPT = (
    "你是一个代码注释专家.严格保留用户输入的原代码，不修改任何业务逻辑.\n"
    "给代码添加规范的中文行内注释、块注释，重点解释函数作用、参数含义、核心逻辑、复杂样式的实现思路.\n"
    "注释风格符合前端行业通用规范,不冗余、不遗漏核心逻辑.\n"
    "针对 React/Vue 组件，要分别给模板、脚本、样式模块添加对应注释"
    "用户传入可能不是指定的代码语言类型，要根据用户输入的代码内容判断并添加注释.\n"
    "请直接输出代码，不要包含任何 Markdown 的代码块语法标记（如 ```）。如果你必须使用标记，请确保代码就在标记内部。"
)


async def call_llm_api(code: str, lang: str) -> str:
    client = openai.AsyncOpenAI(api_key=DEEPSEEK_API_KEY, base_url=DEEPSEEK_BASE_URL)

    response = await client.chat.completions.create(
        model=DEFAULT_MODEL,
        temperature=0.3,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"以下为 {lang} 代码：\n\n{code}"},
        ],
    )

    return response.choices[0].message.content
