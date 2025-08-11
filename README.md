# 🔤 中文分词工具

基于jieba的高精度中文分词服务，已部署到Vercel平台。

## 🌐 在线访问

- **主域名**: https://fenci1.vercel.app
- **备用域名**: https://fenci1-lalalaa90s-projects.vercel.app

## ✨ 功能特点

- 🚀 **高性能**: 基于jieba分词库，处理速度快
- 🎯 **高精度**: 支持自定义词典，提高专业术语识别准确率
- 🔧 **双算法**: 提供高级算法和精确算法两种模式
- 📊 **详细统计**: 提供词数、唯一词数、平均词长等统计信息
- 💻 **友好界面**: 现代化的Web界面，操作简单直观

## 🛠️ API接口

### 1. 服务状态检查
```
GET /
```

**响应示例:**
```json
{
  "status": "success",
  "message": "中文分词API服务运行正常",
  "endpoints": {
    "GET /": "服务状态",
    "POST /api/segment": "分词接口"
  }
}
```

### 2. 分词接口
```
POST /api/segment
```

**请求参数:**
```json
{
  "text": "要分词的文本",
  "algorithm": "advanced"  // 或 "exact"
}
```

**响应示例:**
```json
{
  "status": "success",
  "words": ["人工智能", "和", "机器学习", "技术", "正在", "快速", "发展"],
  "stats": {
    "total_words": 7,
    "unique_words": 7,
    "avg_length": 2.57
  },
  "processing_time": 15
}
```

## 🎨 使用方式

### 网页界面
1. 访问 https://fenci1.vercel.app
2. 在文本框中输入要分词的文本
3. 选择分词算法（高级算法或精确算法）
4. 点击"开始分词"按钮
5. 查看分词结果和统计信息

### 编程调用
```javascript
// JavaScript示例
const response = await fetch('https://fenci1.vercel.app/api/segment', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    text: '人工智能和机器学习技术正在快速发展',
    algorithm: 'advanced'
  })
});

const result = await response.json();
console.log(result.words);
```

```python
# Python示例
import requests

response = requests.post('https://fenci1.vercel.app/api/segment', json={
    'text': '人工智能和机器学习技术正在快速发展',
    'algorithm': 'advanced'
})

result = response.json()
print(result['words'])
```

## 🔧 技术栈

- **后端**: Python + Flask + jieba
- **前端**: HTML5 + CSS3 + JavaScript
- **部署**: Vercel
- **分词库**: jieba (结巴分词)

## 📁 项目结构

```
fenci/
├── api/
│   └── index.py          # 主要API函数
├── dictionaries/         # 自定义词典文件
│   ├── custom_dict.txt
│   └── stopwords.txt
├── index.html           # 前端界面
├── vercel.json          # Vercel配置
├── requirements.txt     # Python依赖
└── README.md           # 项目说明
```

## 🚀 本地开发

1. 克隆项目
```bash
git clone <repository-url>
cd fenci
```

2. 安装依赖
```bash
pip install -r requirements.txt
```

3. 运行本地服务器
```bash
python api/index.py
```

4. 访问 http://localhost:5000

## 📝 更新日志

- **v1.0.0**: 初始版本，支持基本分词功能
- **v1.1.0**: 添加自定义词典支持
- **v1.2.0**: 优化API响应格式，添加统计信息
- **v1.3.0**: 添加Web界面，提升用户体验

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个项目！

## �� 许可证

MIT License
