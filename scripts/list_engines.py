#!/usr/bin/env python3
"""列出所有可用的搜索引擎"""

import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from ddgs.engines import ENGINES


def main():
    print("=" * 60)
    print("可用的搜索引擎列表")
    print("=" * 60)

    for category, engines in ENGINES.items():
        print(f"\n【{category.upper()}】")
        for name, engine_class in engines.items():
            provider = getattr(engine_class, 'provider', 'Unknown')
            priority = getattr(engine_class, 'priority', 0)
            print(f"  - {name:15} (Provider: {provider:15} Priority: {priority})")

    print("\n" + "=" * 60)
    print("使用示例:")
    print("  ddgs text -q 'python' -b google")
    print("  ddgs images -q 'cat' -b duckduckgo")
    print("  ddgs news -q 'technology' -b bing")
    print("=" * 60)

    return 0


if __name__ == "__main__":
    sys.exit(main())
