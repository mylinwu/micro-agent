# micro-agent

一个基于 Flask 的极简 AI Agent Web Demo。

项目启动后会提供一个聊天页面，用户在前端输入请求，后端会把消息发送给 OpenRouter 模型；如果模型返回命令标记，后端会在本机执行命令，并把执行结果继续回传给模型，直到任务结束或当前轮结束。

## 项目结构

```text
.
├─ app.py       # Flask 服务入口
├─ index.html   # 前端聊天页面
├─ Agent.md     # Agent 系统提示词
├─ SKILL.md     # Agent 可用技能说明
└─ README.md
```

## 工作原理

1. 访问 `/` 时，后端直接返回 `index.html`。
2. 前端把用户输入 POST 到 `/chat`。
3. 后端将消息发送给 OpenRouter 模型 `openai/gpt-oss-20b`。
4. 如果模型回复以 `DONE:` 开头，表示任务完成。
5. 如果模型回复中包含 `CMD:`，后端会提取命令并在本机执行，再把结果继续发给模型。
6. 最终后端把 AI 回复步骤和命令执行结果一起返回给前端显示。

## 运行环境

- Python 3.10 及以上
- 可用的 OpenRouter API Key

## 安装依赖

当前仓库里没有 `requirements.txt`，按代码里的实际依赖，至少需要安装：

```bash
pip install flask openrouter
```

如果你的环境里 `pip` 对应的是 Python 2，请改用：

```bash
python -m pip install flask openrouter
```

## 环境变量

启动前需要设置 `OPENROUTER_API_KEY`。

### PowerShell

```powershell
$env:OPENROUTER_API_KEY="your_openrouter_api_key"
```

### CMD

```cmd
set OPENROUTER_API_KEY=your_openrouter_api_key
```

## 启动方式

在项目根目录执行：

```bash
python app.py
```

默认启动参数：

- Host: `0.0.0.0`
- Port: `5000`
- Debug: `True`

启动后在浏览器访问：

```text
http://localhost:5000
```

如果你是在局域网内调试，也可以通过当前机器 IP 加 `5000` 端口访问。

## 使用方式

1. 打开页面。
2. 在输入框中输入任务，例如“列出当前目录”。
3. 点击“发送”或直接回车。
4. 页面会依次显示：
   - 用户输入
   - AI 返回内容
   - 如果有命令执行，还会显示命令执行结果

## 示例

你可以尝试输入：

- `显示当前时间`
- `列出当前目录`
- `创建一个 test.txt 文件`

## 注意事项

- 这个项目会直接执行模型返回的命令，存在明显安全风险，只适合本地实验，不适合直接暴露到公网。
- `app.py` 当前识别的完成标记是 `DONE:`，命令标记是 `CMD:`。
- 但仓库里的 [Agent.md](D:\Works\Claw\Cherry\micro-agent\Agent.md) 写的是 `完成:` 和 `命令:`。这意味着当前提示词和后端解析规则并不完全一致，可能导致命令执行链路无法按预期工作。

## 后续可改进项

- 增加 `requirements.txt`
- 增加异常处理和日志
- 限制允许执行的命令范围
- 修正提示词与后端协议不一致的问题
- 把全局 `messages` 改成按会话隔离，避免多用户互相污染上下文
