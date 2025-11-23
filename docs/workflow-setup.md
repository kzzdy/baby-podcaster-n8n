# n8n 工作流配置详解

## 工作流节点说明

### 1. 定时触发器（Schedule Trigger）

**配置：**
- 触发频率：每 6 小时一次
- 可调整为：每天固定时间（如早上 8 点）

**代码示例：**
```json
{
  "rule": {
    "interval": [{"field": "hours", "hoursInterval": 6}]
  }
}
```

### 2. 抓取热门话题（HTTP Request）

**选题来源推荐：**

**方案 A：知乎热榜**
```
URL: https://www.zhihu.com/api/v4/topics/19551298/feeds/top_activity
话题ID: 19551298（育儿话题）
```

**方案 B：微博热搜**
```
URL: https://weibo.com/ajax/side/hotSearch
筛选关键词：育儿、宝宝、儿童
```

**方案 C：小红书热门**
```
URL: https://www.xiaohongshu.com/web_api/sns/v1/search/notes
关键词：萌娃、育儿、亲子
```

### 3. 筛选话题（Code Node）

**JavaScript 代码：**
```javascript
const items = $input.all();
const filtered = [];

// 定义关键词
const keywords = ['育儿', '宝宝', '儿童', '亲子', '早教', '成长'];
const excludeKeywords = ['广告', '推广', '营销', '代购'];

for (const item of items) {
  const title = item.json.target?.title || '';
  const content = item.json.target?.excerpt || '';
  
  // 检查是否包含目标关键词
  const hasKeyword = keywords.some(k => 
    title.includes(k) || content.includes(k)
  );
  
  // 排除不相关内容
  const hasExclude = excludeKeywords.some(k => 
    title.includes(k) || content.includes(k)
  );
  
  if (hasKeyword && !hasExclude) {
    filtered.push({
      json: {
        title: title,
        content: content,
        source: item.json.target?.url
      }
    });
  }
}

// 返回前 3 个话题
return filtered.slice(0, 3);
```

### 4. 生成播客脚本（HTTP Request）

**DeepSeek API 配置：**
```json
{
  "url": "https://api.deepseek.com/chat/completions",
  "method": "POST",
  "headers": {
    "Authorization": "Bearer {{ $env.DEEPSEEK_API_KEY }}",
    "Content-Type": "application/json"
  },
  "body": {
    "model": "deepseek-chat",
    "messages": [
      {
        "role": "system",
        "content": "你是专业的儿童播客编剧..."
      },
      {
        "role": "user",
        "content": "{{ $json.title }}"
      }
    ],
    "temperature": 0.8,
    "max_tokens": 1000
  }
}
```

**提示词优化：**
```
你是一个专业的儿童播客编剧，擅长创作适合 3-8 岁儿童的内容。

任务：根据话题"{{ topic }}"，创作一个 3-5 分钟的播客脚本。

要求：
1. 语言简单易懂，避免复杂词汇
2. 内容积极向上，传递正能量
3. 加入互动问题，引导孩子思考
4. 使用拟声词和生动描述
5. 控制在 500-800 字

结构：
【开场白】（50字）
- 亲切的问候
- 引出今天的话题

【故事正文】（400-600字）
- 用故事形式展开
- 加入小动物或卡通角色
- 情节简单有趣

【互动环节】（100字）
- 提出 2-3 个问题
- 鼓励孩子思考和回答

【结尾】（50字）
- 总结要点
- 温馨的告别语

请直接输出脚本内容，不要额外说明。
```

### 5. 语音合成（Execute Command）

**命令：**
```bash
python scripts/tts_synthesis.py \
  --text "{{ $json.choices[0].message.content }}" \
  --output "./output/audio_{{ $json.timestamp }}.mp3" \
  --service edge
```

**音色选择：**
- `zh-CN-XiaoxiaoNeural`：温柔女声（推荐）
- `zh-CN-YunxiNeural`：活泼男童声
- `zh-CN-XiaoyiNeural`：甜美女童声

### 6. 生成图像（HTTP Request）

**Stable Diffusion WebUI API：**
```json
{
  "url": "http://localhost:7860/sdapi/v1/txt2img",
  "method": "POST",
  "body": {
    "prompt": "cute baby, cartoon style, colorful background, happy expression, chibi, kawaii, high quality, 4k",
    "negative_prompt": "ugly, blurry, low quality, adult, realistic, photo",
    "steps": 20,
    "width": 512,
    "height": 512,
    "cfg_scale": 7,
    "sampler_name": "DPM++ 2M Karras"
  }
}
```

**提示词模板：**
```
正向提示词：
cute baby [动作/表情], cartoon style, colorful background, 
chibi, kawaii, pastel colors, soft lighting, high quality, 4k

负向提示词：
ugly, blurry, low quality, adult, realistic, photo, 
dark, scary, violent
```

### 7. 合成视频（Execute Command）

**命令：**
```bash
python scripts/video_composer.py \
  --audio "./output/audio_{{ $json.timestamp }}.mp3" \
  --image "./output/image_{{ $json.timestamp }}.png" \
  --output "./output/video_{{ $json.timestamp }}.mp4"
```

### 8. 发布到小红书（Execute Command）

**命令：**
```bash
python scripts/xiaohongshu_api.py \
  --video "./output/video_{{ $json.timestamp }}.mp4" \
  --title "{{ $json.title }}" \
  --content "{{ $json.description }}" \
  --tags "萌娃,育儿,播客,亲子,早教"
```

## 错误处理

在每个节点添加错误处理：

```javascript
// 在 Code Node 中
try {
  // 主要逻辑
} catch (error) {
  return [{
    json: {
      error: true,
      message: error.message,
      node: 'node_name'
    }
  }];
}
```

## 监控和日志

添加日志节点记录执行情况：

```javascript
// 记录到文件
const fs = require('fs');
const logData = {
  timestamp: new Date().toISOString(),
  topic: $json.title,
  status: 'success',
  video_url: $json.video_url
};

fs.appendFileSync(
  './logs/production.log',
  JSON.stringify(logData) + '\n'
);
```
