#!/usr/bin/env python3
"""快速测试所有搜索引擎脚本"""

import subprocess
import sys
from pathlib import Path

# 测试配置（扁平化路径）
TESTS = [
    # 文本搜索
    ("Google文本", ["python", "scripts/google_text.py", "-q", "python", "-m", "2"]),
    ("DuckDuckGo文本", ["python", "scripts/duckduckgo_text.py", "-q", "python", "-m", "2"]),
    ("Brave文本", ["python", "scripts/brave_text.py", "-q", "python", "-m", "2"]),

    # 图片搜索
    ("DuckDuckGo图片", ["python", "scripts/duckduckgo_images.py", "-q", "cat", "-m", "2"]),

    # 视频搜索
    ("DuckDuckGo视频", ["python", "scripts/duckduckgo_videos.py", "-q", "python", "-m", "2"]),

    # 新闻搜索
    ("DuckDuckGo新闻", ["python", "scripts/duckduckgo_news.py", "-q", "technology", "-m", "2"]),

    # 书籍搜索
    ("Anna's Archive书籍", ["python", "scripts/annasarchive_books.py", "-q", "python", "-m", "2"]),
]


def run_test(name, command):
    """运行单个测试"""
    print(f"\n{'='*60}")
    print(f"测试: {name}")
    print(f"{'='*60}")

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            print(f"✅ {name} - 成功")
            # 显示前3行输出
            lines = result.stdout.strip().split('\n')[:3]
            for line in lines:
                print(f"   {line}")
            return True
        else:
            print(f"❌ {name} - 失败")
            if result.stderr:
                print(f"   错误: {result.stderr[:200]}")
            return False

    except subprocess.TimeoutExpired:
        print(f"⏱️ {name} - 超时")
        return False
    except Exception as e:
        print(f"❌ {name} - 异常: {e}")
        return False


def main():
    print("🚀 开始测试所有搜索引擎脚本...")
    print(f"工作目录: {Path.cwd()}")

    results = []
    for name, command in TESTS:
        success = run_test(name, command)
        results.append((name, success))

    # 汇总结果
    print(f"\n{'='*60}")
    print("测试汇总")
    print(f"{'='*60}")

    success_count = sum(1 for _, success in results if success)
    total_count = len(results)

    for name, success in results:
        status = "✅" if success else "❌"
        print(f"{status} {name}")

    print(f"\n总计: {success_count}/{total_count} 通过")

    return 0 if success_count == total_count else 1


if __name__ == "__main__":
    sys.exit(main())
