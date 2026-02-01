# DDGS 独立搜索脚本

这个目录包含了独立的CLI搜索脚本，每个脚本都可以单独运行，无需安装整个包。

## 📁 文件列表

### 文本搜索
- `google_text.py` - Google文本搜索
- `duckduckgo_text.py` - DuckDuckGo文本搜索
- `brave_text.py` - Brave文本搜索
- `bing_text.py` - Bing文本搜索
- `yahoo_text.py` - Yahoo文本搜索
- `yandex_text.py` - Yandex文本搜索
- `mojeek_text.py` - Mojeek文本搜索
- `wikipedia_text.py` - Wikipedia搜索
- `grokipedia_text.py` - Grokipedia搜索

### 图片搜索
- `duckduckgo_images.py` - DuckDuckGo图片搜索

### 视频搜索
- `duckduckgo_videos.py` - DuckDuckGo视频搜索

### 新闻搜索
- `duckduckgo_news.py` - DuckDuckGo新闻搜索
- `bing_news.py` - Bing新闻搜索
- `yahoo_news.py` - Yahoo新闻搜索

### 书籍搜索
- `annasarchive_books.py` - Anna's Archive书籍搜索

### 工具脚本
- `list_engines.py` - 列出所有可用的搜索引擎
- `test_all.py` - 测试所有搜索脚本

## 🚀 使用方法

### 基本用法

```bash
# 文本搜索
python scripts/google_text.py -q "python programming" -m 5
python scripts/duckduckgo_text.py -q "AI" -m 10

# 图片搜索
python scripts/duckduckgo_images.py -q "cat" -m 10

# 视频搜索
python scripts/duckduckgo_videos.py -q "python tutorial" -m 5

# 新闻搜索
python scripts/duckduckgo_news.py -q "technology" -m 5

# 书籍搜索
python scripts/annasarchive_books.py -q "python" -m 5
```

### 高级选项

```bash
# 指定地区和安全搜索
python scripts/google_text.py -q "python" -m 10 -r us-en -s off

# 时间限制（d=天, w=周, m=月, y=年）
python scripts/google_text.py -q "AI news" -m 10 -t d

# 保存到文件
python scripts/google_text.py -q "python" -m 10 -o results.json
python scripts/google_text.py -q "python" -m 10 -o results.txt

# JSON格式输出
python scripts/google_text.py -q "python" -m 10 --json

# 使用代理
python scripts/google_text.py -q "python" -m 10 --proxy http://127.0.0.1:7890

# 设置超时
python scripts/google_text.py -q "python" -m 10 --timeout 20
```

### 图片搜索高级选项

```bash
# 指定图片尺寸
python scripts/duckduckgo_images.py -q "sunset" -m 20 --size Large

# 指定图片颜色
python scripts/duckduckgo_images.py -q "flower" -m 20 --color Red

# 指定图片类型
python scripts/duckduckgo_images.py -q "logo" -m 20 --type transparent

# 指定图片布局
python scripts/duckduckgo_images.py -q "wallpaper" -m 20 --layout Wide
```

### 视频搜索高级选项

```bash
# 指定视频分辨率
python scripts/duckduckgo_videos.py -q "tutorial" -m 10 --resolution high

# 指定视频时长
python scripts/duckduckgo_videos.py -q "music" -m 10 --duration short

# 指定视频许可证
python scripts/duckduckgo_videos.py -q "education" -m 10 --license creativeCommon
```

## 🧪 测试所有脚本

运行测试脚本来验证所有搜索引擎是否正常工作：

```bash
python scripts/test_all.py
```

## 📋 列出所有可用引擎

```bash
python scripts/list_engines.py
```

## 📝 参数说明

### 通用参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `-q, --query` | 搜索关键词（必需） | - |
| `-m, --max-results` | 最大结果数 | 10 |
| `-r, --region` | 地区代码 | us-en |
| `-s, --safesearch` | 安全搜索 (on/moderate/off) | moderate |
| `-t, --timelimit` | 时间限制 (d/w/m/y) | - |
| `-p, --page` | 页码 | 1 |
| `-o, --output` | 保存到文件 | - |
| `--json` | JSON格式输出 | False |
| `--proxy` | 代理地址 | - |
| `--timeout` | 超时时间(秒) | 10 |

### 图片搜索专用参数

| 参数 | 说明 | 可选值 |
|------|------|--------|
| `--size` | 图片尺寸 | Small, Medium, Large, Wallpaper |
| `--color` | 图片颜色 | Red, Blue, Green, Yellow, etc. |
| `--type` | 图片类型 | photo, clipart, gif, transparent, line |
| `--layout` | 图片布局 | Square, Tall, Wide |
| `--license` | 图片许可证 | - |

### 视频搜索专用参数

| 参数 | 说明 | 可选值 |
|------|------|--------|
| `--resolution` | 视频分辨率 | high, standard |
| `--duration` | 视频时长 | short, medium, long |
| `--license` | 视频许可证 | creativeCommon, youtube |

## 🔧 依赖要求

这些脚本依赖于主项目的 `ddgs` 包。确保你在项目根目录运行脚本，或者已经安装了 `ddgs` 包：

```bash
# 在项目根目录运行
python scripts/google_text.py -q "python" -m 5

# 或者安装包后运行
pip install -e .
python scripts/google_text.py -q "python" -m 5
```

## 📖 示例

### 示例1：搜索Python相关内容

```bash
# 使用Google搜索
python scripts/google_text.py -q "python programming" -m 5

# 使用DuckDuckGo搜索
python scripts/duckduckgo_text.py -q "python programming" -m 5

# 使用Brave搜索
python scripts/brave_text.py -q "python programming" -m 5
```

### 示例2：搜索最新科技新闻

```bash
# 搜索今天的科技新闻
python scripts/duckduckgo_news.py -q "technology" -m 10 -t d

# 搜索本周的AI新闻
python scripts/bing_news.py -q "artificial intelligence" -m 10 -t w
```

### 示例3：搜索并保存结果

```bash
# 保存为JSON格式
python scripts/google_text.py -q "machine learning" -m 20 -o ml_results.json

# 保存为文本格式
python scripts/google_text.py -q "machine learning" -m 20 -o ml_results.txt
```

### 示例4：搜索图片

```bash
# 搜索高清壁纸
python scripts/duckduckgo_images.py -q "nature wallpaper" -m 20 --size Wallpaper

# 搜索红色的花
python scripts/duckduckgo_images.py -q "flower" -m 20 --color Red --size Large
```

### 示例5：搜索视频

```bash
# 搜索短视频教程
python scripts/duckduckgo_videos.py -q "python tutorial" -m 10 --duration short

# 搜索高清视频
python scripts/duckduckgo_videos.py -q "documentary" -m 10 --resolution high
```

### 示例6：搜索书籍

```bash
# 搜索Python编程书籍
python scripts/annasarchive_books.py -q "python programming" -m 10

# 搜索机器学习书籍并保存
python scripts/annasarchive_books.py -q "machine learning" -m 20 -o books.json
```

## 🌐 支持的地区代码

常用地区代码：
- `us-en` - 美国英语
- `uk-en` - 英国英语
- `cn-zh` - 中国中文
- `jp-jp` - 日本日语
- `de-de` - 德国德语
- `fr-fr` - 法国法语
- `ru-ru` - 俄罗斯俄语

## ⚠️ 注意事项

1. 某些搜索引擎可能需要代理才能访问
2. 搜索结果数量可能少于请求的数量
3. 不同搜索引擎的结果格式可能略有不同
4. 建议设置合理的超时时间，避免长时间等待
5. 频繁请求可能会被搜索引擎限制

## 📄 许可证

MIT License
