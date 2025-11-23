# 常见问题解答

## 安装和配置

### Q1: n8n 安装失败怎么办？

**A:** 尝试以下方法：

```bash
# 方法 1：使用 npx（无需安装）
npx n8n

# 方法 2：使用 Docker
docker run -it --rm \
  --name n8n \
  -p 5678:5678 \
  -v ~/.n8n:/home/node/.n8n \
  n8nio/n8n

# 方法 3：全局安装
npm install -g n8n
```

### Q2: Python 脚本运行报错？

**A:** 确保安装了所有依赖：

```bash
# 安装 Python 依赖
pip install -r requirements.txt

# 如果使用 Azure TTS
pip install azure-cognitiveservices-speech

# 如果使用 Edge TTS
pip install edge-tts
```

### Q3: FFmpeg 未找到？

**A:** 需要单独安装 FFmpeg：

**Windows:**
```bash
# 使用 Chocolatey
choco install ffmpeg

# 或下载安装包
# https://ffmpeg.org/download.html
```

**Mac:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt install ffmpeg
```

## 功能问题

### Q4: 生成的脚本质量不好？

**A:** 优化提示词：

1. **增加示例**：在提示词中加入优秀脚本示例
2. **调整温度**：降低 temperature 参数（0.5-0.7）
3. **多次生成**：生成 3 个版本，选择最好的

```javascript
// 在 n8n 中添加循环节点
for (let i = 0; i < 3; i++) {
  // 生成脚本
  // 评分
  // 选择最高分
}
```

### Q5: 语音合成听起来不自然？

**A:** 调整 TTS 参数：

**Edge TTS:**
```python
# 调整语速和音调
communicate = edge_tts.Communicate(
    text,
    voice,
    rate='+10%',  # 加快 10%
    pitch='+5Hz'  # 提高音调
)
```

**Azure TTS:**
```xml
<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="zh-CN">
  <voice name="zh-CN-XiaoxiaoNeural">
    <prosody rate="1.1" pitch="+5%">
      你的文本内容
    </prosody>
  </voice>
</speak>
```

### Q6: 图像生成效果不理想？

**A:** 优化提示词和参数：

```json
{
  "prompt": "masterpiece, best quality, cute baby, cartoon style, colorful, happy, chibi, kawaii",
  "negative_prompt": "ugly, blurry, low quality, bad anatomy, deformed, adult, realistic",
  "steps": 30,  // 增加步数
  "cfg_scale": 8,  // 提高引导强度
  "sampler_name": "DPM++ 2M Karras"
}
```

**推荐模型：**
- Anything V5（二次元风格）
- Counterfeit V3（可爱风格）
- Pastel Mix（柔和色彩）

### Q7: 小红书发布失败？

**A:** 检查以下几点：

1. **Cookie 是否过期**
   - 重新获取 Cookie
   - 确保包含所有必要字段

2. **视频格式是否正确**
   - 分辨率：1080x1920（竖屏）
   - 编码：H.264
   - 时长：15秒-5分钟

3. **内容是否违规**
   - 避免敏感词汇
   - 不要包含广告信息

4. **频率限制**
   - 不要短时间内发布太多
   - 建议间隔 30 分钟以上

## 成本问题

### Q8: 如何降低成本？

**A:** 使用免费方案：

1. **脚本生成**：使用通义千问免费额度
2. **语音合成**：使用 Edge TTS（完全免费）
3. **图像生成**：本地部署 Stable Diffusion
4. **视频合成**：使用 FFmpeg（免费）

**预计成本：¥0.01-0.02/条**

### Q9: 免费额度用完了怎么办？

**A:** 多账号策略：

1. 注册多个阿里云账号（通义千问）
2. 在 n8n 中配置多个 API Key
3. 轮流使用，延长免费期

```javascript
// 在 n8n 中随机选择 API Key
const apiKeys = [
  process.env.QWEN_API_KEY_1,
  process.env.QWEN_API_KEY_2,
  process.env.QWEN_API_KEY_3
];

const randomKey = apiKeys[Math.floor(Math.random() * apiKeys.length)];
```

## 性能问题

### Q10: 生成速度太慢？

**A:** 优化方案：

1. **并行处理**
   - 同时生成多个脚本
   - 音频和图像并行生成

2. **本地缓存**
   - 缓存常用图像
   - 复用相似脚本

3. **批量处理**
   - 一次性生成 10 条内容
   - 定时发布

### Q11: Stable Diffusion 生成太慢？

**A:** 优化配置：

1. **降低分辨率**：512x512 → 384x384
2. **减少步数**：30 → 20
3. **使用更快的采样器**：DPM++ 2M Karras
4. **启用 xformers**：提升 30% 速度

```bash
# 启动时添加参数
webui-user.bat --xformers --medvram
```

## 内容质量

### Q12: 如何提高内容质量？

**A:** 多维度优化：

1. **选题质量**
   - 筛选热门话题
   - 关注用户反馈
   - 分析竞品内容

2. **脚本质量**
   - 使用更好的模型（GPT-4）
   - 人工审核和修改
   - 建立脚本模板库

3. **音视频质量**
   - 使用高质量 TTS
   - 添加背景音乐
   - 加入字幕和特效

### Q13: 如何避免内容重复？

**A:** 去重机制：

```javascript
// 在 n8n 中添加去重节点
const fs = require('fs');
const historyFile = './history.json';

// 读取历史记录
const history = JSON.parse(fs.readFileSync(historyFile));

// 检查是否重复
const isDuplicate = history.some(item => 
  item.title === $json.title
);

if (isDuplicate) {
  throw new Error('话题重复，跳过');
}

// 记录新话题
history.push({
  title: $json.title,
  timestamp: Date.now()
});

fs.writeFileSync(historyFile, JSON.stringify(history));
```

## 法律和合规

### Q14: 使用 AI 生成内容是否合法？

**A:** 注意以下几点：

1. **版权声明**：标注"AI 生成内容"
2. **内容审核**：人工审核避免违规
3. **用户协议**：遵守平台规则
4. **商业使用**：确认 API 服务条款

### Q15: 小红书会封号吗？

**A:** 降低风险：

1. **使用小号测试**
2. **控制发布频率**（每天 3-5 条）
3. **内容多样化**（不要完全相同）
4. **人工审核**（避免敏感内容）
5. **模拟真人行为**（随机时间发布）

## 技术支持

### Q16: 遇到问题如何获取帮助？

**A:** 多种渠道：

1. **查看日志**
   ```bash
   # n8n 日志
   ~/.n8n/logs/
   
   # Python 脚本日志
   ./logs/
   ```

2. **社区支持**
   - n8n 论坛：https://community.n8n.io/
   - GitHub Issues
   - 技术交流群

3. **文档资源**
   - n8n 官方文档
   - API 服务商文档
   - 本项目 README

### Q17: 如何贡献代码？

**A:** 欢迎贡献：

1. Fork 本项目
2. 创建功能分支
3. 提交 Pull Request
4. 等待审核合并

**贡献方向：**
- 新增 TTS 服务支持
- 优化提示词模板
- 添加更多发布平台
- 改进错误处理
