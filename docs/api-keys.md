# API 密钥获取指南

## 1. DeepSeek API（推荐）

**价格：** ¥0.001/1K tokens（输入），¥0.002/1K tokens（输出）

**获取步骤：**
1. 访问 https://platform.deepseek.com/
2. 注册账号（支持手机号/邮箱）
3. 进入"API Keys"页面
4. 点击"创建新密钥"
5. 复制密钥到 `.env` 文件

**充值：**
- 最低充值：¥10
- 支持支付宝/微信支付

## 2. 通义千问 API

**价格：** ¥0.0008/1K tokens
**免费额度：** 100万 tokens/月

**获取步骤：**
1. 访问 https://dashscope.aliyun.com/
2. 使用阿里云账号登录
3. 开通"通义千问"服务
4. 创建 API Key
5. 复制到 `.env` 文件

## 3. Edge TTS（免费，推荐）

**价格：** 完全免费，无需密钥

**安装：**
```bash
pip install edge-tts
```

**测试：**
```bash
edge-tts --text "你好，我是萌宝播客" --write-media test.mp3
```

## 4. Azure TTS

**价格：** 免费额度 500万字符/月

**获取步骤：**
1. 访问 https://azure.microsoft.com/zh-cn/
2. 注册 Azure 账号（需要信用卡验证，但不会扣费）
3. 创建"语音服务"资源
4. 选择区域：East Asia（东亚）
5. 获取密钥和区域信息
6. 复制到 `.env` 文件

**配置示例：**
```env
AZURE_TTS_KEY=your_key_here
AZURE_TTS_REGION=eastasia
```

## 5. Stable Diffusion WebUI（本地部署）

**价格：** 完全免费

**安装步骤：**

### Windows:
```bash
# 1. 安装 Python 3.10
# 2. 安装 Git
# 3. 克隆仓库
git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui.git
cd stable-diffusion-webui

# 4. 运行安装脚本
webui-user.bat
```

### Linux/Mac:
```bash
git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui.git
cd stable-diffusion-webui
./webui.sh
```

**下载模型：**
1. 访问 https://civitai.com/
2. 搜索"Anything V5"或"Counterfeit V3"
3. 下载模型文件（.safetensors）
4. 放到 `models/Stable-diffusion/` 目录

**启动 API：**
```bash
# 添加 --api 参数
webui-user.bat --api
```

访问 http://localhost:7860 确认运行成功。

## 6. 通义万相 API

**价格：** ¥0.08/张
**免费额度：** 500次/月

**获取步骤：**
1. 访问 https://tongyi.aliyun.com/wanxiang/
2. 使用阿里云账号登录
3. 开通服务
4. 创建 API Key
5. 复制到 `.env` 文件

## 7. 小红书 Cookie

**注意：** 小红书没有官方 API，需要使用 Cookie 模拟登录。

**获取步骤：**
1. 使用 Chrome 浏览器登录小红书网页版
2. 按 F12 打开开发者工具
3. 切换到"Network"标签
4. 刷新页面
5. 找到任意请求，查看 Request Headers
6. 复制完整的 Cookie 值
7. 粘贴到 `.env` 文件

**Cookie 示例：**
```env
XHS_COOKIE="web_session=xxx; xsecappid=xxx; a1=xxx; webId=xxx"
```

**注意事项：**
- Cookie 会过期，需要定期更新
- 不要分享你的 Cookie
- 建议使用小号测试

## 8. 环境变量配置

创建 `.env` 文件：

```env
# AI 大模型
DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxx
DEEPSEEK_BASE_URL=https://api.deepseek.com

# 语音合成（选择一个）
USE_EDGE_TTS=true
# AZURE_TTS_KEY=your_key
# AZURE_TTS_REGION=eastasia

# 图像生成（选择一个）
SD_WEBUI_URL=http://localhost:7860
# TONGYI_WANXIANG_KEY=your_key

# 小红书
XHS_COOKIE=your_cookie_here
XHS_USER_AGENT=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36

# 存储路径
CONTENT_OUTPUT_DIR=./output
TEMP_DIR=./temp
```

## 安全建议

1. **不要提交 `.env` 文件到 Git**
   ```bash
   echo ".env" >> .gitignore
   ```

2. **定期轮换密钥**
   - 每月更换一次 API Key
   - 及时删除不用的密钥

3. **限制 API 配额**
   - 在服务商后台设置每日限额
   - 避免意外超支

4. **监控使用情况**
   - 定期检查 API 调用量
   - 设置告警通知
