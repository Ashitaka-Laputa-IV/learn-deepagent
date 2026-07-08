## 环境配置

1. **使用 uv 创建 Python 虚拟环境（推荐 3.12）**

   ```bash
   uv venv --python 3.12
   ```

   执行后会在当前目录生成 `.venv` 文件夹。

2. **使用清华源安装依赖**

   ```bash
   $env:UV_INDEX_URL = "https://pypi.tuna.tsinghua.edu.cn/simple"
   uv pip install -r requirements.txt
   ```

   主要依赖：`deepagents`、`langchain-openai`

3. **激活虚拟环境**

   ```bash
   .venv\Scripts\activate
   ```

   激活后可通过以下命令验证：

   ```bash
   python --version
   python -c "import deepagents; print(deepagents.__version__)"
   python -c "import langchain_openai; print('ok')"
   ```

4. **配置 API_KEY（DeepSeek 示例）**

   在项目根目录创建 `.env` 文件（参考 `.env.example`）：

   ```env
   MODEL_NAME="deepseek-v4-flash"
   MODEL_BASE_URL="https://api.deepseek.com"
   API_KEY=sk-your-api-key-here
   ```

   - `MODEL_NAME` — 模型名称（如 `deepseek-v4-flash`、`deepseek-v4-pro`）
   - `MODEL_BASE_URL` — API 地址
   - `API_KEY` — 从 [DeepSeek 平台](https://platform.deepseek.com) 申请的 Key

5. **配置 LangSmith 观测（可选）**

   LangSmith 用于追踪 agent 的完整调用链路，方便调试和分析。在 `.env` 中添加：

   ```env
   LANGSMITH_TRACING=true
   LANGSMITH_ENDPOINT="https://apac.api.smith.langchain.com"
   LANGSMITH_API_KEY=lsv2_pt_your-langsmith-api-key
   LANGSMITH_PROJECT="learn-deepagent-demo"
   ```

   - `LANGSMITH_TRACING` — 开启追踪
   - `LANGSMITH_ENDPOINT` — API 端点（亚太区域用 `apac.api.smith.langchain.com`）
   - `LANGSMITH_API_KEY` — 从 [LangSmith](https://smith.langchain.com) 申请的 Key
   - `LANGSMITH_PROJECT` — 项目名称(需要创建一个proj)

   完整示例见 `codes/2. 使用langsmith观测完整流程/main.py`。

## 推荐内容

本课程基于 [DeepAgents 实战教程](https://datawhalechina.github.io/deepagents-in-action/)，B 站有同步课程视频（UP 主：沧海九粟）。