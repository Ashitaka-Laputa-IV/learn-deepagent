import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend

# 加载 env（LangSmith / 模型配置均从 .env 自动读取）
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

# 虚拟文件系统的根目录（统一落盘到 ./workspace）
FS_ROOT = os.path.join(os.path.dirname(__file__), "workspace")
os.makedirs(FS_ROOT, exist_ok=True)

# deepagents 内置 FilesystemMiddleware 已提供 write_file / read_file / ls /
# glob / grep / edit_file 工具；这里只需把 backend 设为真实磁盘后端，
# virtual_mode=True 会把相对路径映射到 root_dir 并阻止越界写。
backend = FilesystemBackend(root_dir=FS_ROOT, virtual_mode=True)

agent = create_deep_agent(
    model=model,
    backend=backend,
    system_prompt=(
        "你是一个虚拟文件系统助手，运行在本地工作目录中。"
        "用户让你创建文件时，使用 write_file 工具把内容写入磁盘；"
        "需要确认或读取时，使用 read_file / ls 工具。"
        "写入 Python 文件时，请写出可运行、规范的代码。"
    ),
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "帮我写一个打印杨辉三角的函数, 使用py实现"}]}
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
