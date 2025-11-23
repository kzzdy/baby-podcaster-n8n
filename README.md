# 萌宝播客自动化生产系统

基于 n8n 的全自动萌娃内容生产流水线，从选题到发布小红书全程无人值守。

## 系统架构

```
选题源 → AI筛选 → 脚本生成 → 语音合成 → 图像生成 → 视频合成 → 小红书发布
```

## 成本预估（单条内容）

- 脚本生成：¥0.01-0.05（使用 DeepSeek/通义千问）
- 语音合成：¥0.02-0.10（Azure TTS 免费额度/阿里云）
- 图像生成：¥0.05-0.20（Stable Diffusion 本地部署/通义万相）
- 视频合成：免费（FFmpeg 本地处理）
- **总成本：¥0.08-0.35/条**

## 技术栈

- **自动化引擎**: n8n (开源工作流)
- **大语言模型**: DeepSeek API / 通义千问 / GLM-4
- **语音合成**: Azure TTS / 阿里云 TTS / Edge TTS (免费)
- **图像生成**: Stable Diffusion WebUI / 通义万相
- **视频合成**: FFmpeg + Python
- **发布平台**: 小红书 Web API

## 快速开始

### 1. 安装 n8n

```bash
npm install -g n8n
# 或使用 Docker
docker run -it --rm --name n8n -p 5678:5678 -v ~/.n8n:/home/node/.n8n n8nio/n8n
```

### 2. 配置环境变量

复制 `.env.example` 到 `.env` 并填入你的 API 密钥。

### 3. 导入工作流

在 n8n 界面导入 `workflows/mengbao-podcast-workflow.json`

### 4. 启动服务

```bash
n8n start
```

访问 http://localhost:5678 开始使用。

## 目录结构

```
├── workflows/              # n8n 工作流 JSON 文件
├── scripts/               # 辅助脚本
│   ├── video_composer.py  # 视频合成脚本
│   └── xiaohongshu_api.py # 小红书发布脚本
├── prompts/               # AI 提示词模板
├── config/                # 配置文件
└── docs/                  # 详细文档
```

## 详细文档

- [工作流配置指南](docs/workflow-setup.md)
- [API 密钥获取](docs/api-keys.md)
- [成本优化建议](docs/cost-optimization.md)
- [常见问题](docs/faq.md)
