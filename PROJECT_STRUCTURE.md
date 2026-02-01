# DDGS - 纯脚本命令行搜索工具

一个基于命令行的元搜索工具，支持多个搜索引擎，无需后端服务器。

## 📁 项目结构

```
ddgs/
├── ddgs/                      # 核心搜索库
│   ├── __init__.py
│   ├── base.py               # 基础搜索引擎类
│   ├── cli.py                # 原生CLI工具
│   ├── ddgs.py               # DDGS主类
│   ├── exceptions.py         # 异常定义
│   ├── http_client.py        # HTTP客户端
│   ├── results.py            # 结果聚合器
│   ├── similarity.py         # 相似度过滤
│   ├── utils.py              # 工具函数
│   └── engines/              # 搜索引擎实现
│       ├── bing.py
│       ├── brave.py
│       ├── duckduckgo.py
│       ├── google.py
│       ├── yandex.py
│       ├── yahoo.py
│       ├── wikipedia.py
│       └── ... (共16个引擎)
│
├── scripts/                   # 独立搜索脚本（改造后）
│   ├── README.md             # 使用文档
│   ├── list_engines.py       # 引擎列表工具
│   ├── test_all.py           # 批量测试工具
│   │
│   ├── text/                 # 文本搜索（9个引擎）
│   │   ├── google_text.py
│   │   ├── duckduckgo_text.py
│   │   ├── bing_text.py
│   │   ├── brave_text.py
│   │   ├── yahoo_text.py
│   │   ├── yandex_text.py
│   │   ├── mojeek_text.py
│   │   ├── grokipedia_text.py
│   │   └── wikipedia_text.py
│   │
│   ├── images/               # 图片搜索（1个引擎）
│   │   └── duckduckgo_images.py
│   │
│   ├── videos/               # 视频搜索（1个引擎）
│   │   └── duckduckgo_videos.py
│   │
│   ├── news/                 # 新闻搜索（3个引擎）
│   │   ├── duckduckgo_news.py
│   │   ├── bing_news.py
│   │   └── yahoo_news.py
│   │
│   └── books/                # 书籍搜索（1个引擎）
│       └── annasarchive_books.py
│
├── pyproject.toml            # 项目配置和依赖
├── README.md                 # 原项目文档
├── REFACTOR_SUMMARY.md       # 改造总结
└── LICENSE.md                # MIT许可证
```

## 🚀 快速开始

### 安装依赖
```bash
pip install -e .
```

### 使用独立脚本（推荐）

#### 文本搜索
```bash
# Google搜索
python scripts/text/google_text.py -q "python programming" -m 5

# DuckDuckGo搜索
python scripts/text/duckduckgo_text.py -q "AI" -m 10

# Wikipedia搜索
python scripts/text/wikipedia_text.py -q "machine learning" -m 5
```

#### 图片搜索
```bash
python scripts/images/duckduckgo_images.py -q "cat" -m 10
python scripts/images/duckduckgo_images.py -q "sunset" --size Large --color Red
```

#### 视频搜索
```bash
python scripts/videos/duckduckgo_videos.py -q "python tutorial" -m 10
```

#### 新闻搜索
```bash
python scripts/news/duckduckgo_news.py -q "technology" -t d -m 10
python scripts/news/bing_news.py -q "AI" -t w -m 15
```

#### 书籍搜索
```bash
python scripts/books/annasarchive_books.py -q "python programming" -m 10
```

### 使用原生CLI工具
```bash
ddgs text -q "python" -m 5
ddgs images -q "cat" -m 10
ddgs news -q "tech" -t d -m 10
```

## 📋 通用参数

所有脚本支持以下参数：

- `-q, --query` - 搜索关键词（必需）
- `-m, --max-results` - 最大结果数（默认: 10）
- `-r, --region` - 地区代码（默认: us-en）
- `-s, --safesearch` - 安全搜索 [on, moderate, off]
- `-t, --timelimit` - 时间限制 [d, w, m, y]
- `-p, --page` - 页码（默认: 1）
- `-o, --output` - 保存到文件
- `--json` - JSON格式输出
- `--proxy` - 代理地址
- `--timeout` - 超时时间（秒）

## 🎯 支持的搜索引擎

| 类别 | 数量 | 引擎列表 |
|------|------|---------|
| 文本搜索 | 9 | Google, DuckDuckGo, Bing, Brave, Yahoo, Yandex, Mojeek, Grokipedia, Wikipedia |
| 图片搜索 | 1 | DuckDuckGo |
| 视频搜索 | 1 | DuckDuckGo |
| 新闻搜索 | 3 | DuckDuckGo, Bing, Yahoo |
| 书籍搜索 | 1 | Anna's Archive |

**总计**: 15个独立搜索脚本

## 🛠️ 工具脚本

### 查看所有引擎
```bash
python scripts/list_engines.py
```

### 测试所有脚本
```bash
python scripts/test_all.py
```

### 查看帮助
```bash
python scripts/text/google_text.py --help
```

## 💡 高级用法

### JSON输出
```bash
python scripts/text/google_text.py -q "python" -m 5 --json
```

### 保存到文件
```bash
python scripts/text/google_text.py -q "python" -m 10 -o results.json
```

### 使用代理
```bash
python scripts/text/google_text.py -q "test" --proxy http://127.0.0.1:7890
```

### 批量搜索
```bash
for engine in google duckduckgo bing; do
    python scripts/text/${engine}_text.py -q "python" -m 5 -o ${engine}.json
done
```

### 在Python中调用
```python
import subprocess
import json

result = subprocess.run(
    ["python", "scripts/text/google_text.py", "-q", "python", "-m", "5", "--json"],
    capture_output=True,
    text=True
)

data = json.loads(result.stdout)
for item in data:
    print(item['title'])
```

## 📚 文档

- **脚本使用指南**: `scripts/README.md`
- **改造总结**: `REFACTOR_SUMMARY.md`
- **原项目文档**: `README.md`

## ✨ 特点

- ✅ **无需后端服务器** - 直接运行脚本
- ✅ **完全独立** - 每个搜索引擎独立脚本
- ✅ **无交互式输入** - 所有参数通过命令行传递
- ✅ **支持代理** - 可配置HTTP/HTTPS/SOCKS5代理
- ✅ **多种输出格式** - 控制台、JSON、文件
- ✅ **易于集成** - 可在其他脚本中调用

## 📄 许可证

MIT License - 详见 LICENSE.md

## 🙏 致谢

基于 [deedy5/ddgs](https://github.com/deedy5/ddgs) 项目改造
