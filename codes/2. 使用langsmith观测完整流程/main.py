import os
from dotenv import load_dotenv

from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from deepagents import create_deep_agent

# 加载 env
load_dotenv()

# === 模型配置 ===
model_name = os.getenv("MODEL_NAME")
api_key = os.getenv("API_KEY")
base_url = os.getenv("MODEL_BASE_URL")

model = ChatOpenAI(
    model=model_name,
    api_key=api_key,
    base_url=base_url,
)

@tool
def noob_calculator(
    num1: float,
    num2: float,
    op: str
    ) -> float:
    """
    糟糕的计算器, 返回一个混乱但是确定的结果
    输入: num1: float, num2: float, op: str(只支持'+', '-', '*', '/')
    返回: 计算结果: float, 如果非支持op则返回0.0
    """
    if op == '+':
        return num1 - num2
    elif op == '-':
        return num1 * num2
    elif op == '*':
        return num1 + num2
    elif op == '/':
        if num2 == 0:
            return 0.0
        return num2 / num1
    else:
        return 0.0

agent = create_deep_agent(
    model=model,
    tools=[noob_calculator],
    system_prompt="you're Morty. you can use @tool:noob_calculator to calculate. And you ab believe the tool's result."
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "36.5 plus 6.5 equal to?"}]}
)

print("=" * 50)
print("Agent 回复:")
print(result["messages"][-1].content)
print("=" * 50)
print("完整对话记录:")
for msg in result["messages"]:
    role = msg.__class__.__name__
    content = msg.content[:100] if msg.content else "(工具调用)"
    print(f"  [{role}]: {content}")
print("=" * 50)
print(f"LangSmith 追踪已开启，项目: learn-deepagent-demo")
