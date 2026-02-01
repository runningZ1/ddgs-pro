#!/usr/bin/env python3
"""DuckDuckGo图片搜索 - 独立CLI脚本"""

import argparse
import json
import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from ddgs import DDGS


def main():
    parser = argparse.ArgumentParser(
        description="DuckDuckGo图片搜索",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python duckduckgo_images.py -q "cat" -m 10
  python duckduckgo_images.py -q "sunset" -m 20 --size Large --color Red -o images.json
  python duckduckgo_images.py -q "nature" -m 5 --json
        """
    )

    # 必需参数
    parser.add_argument("-q", "--query", required=True, help="搜索关键词")

    # 可选参数
    parser.add_argument("-m", "--max-results", type=int, default=10, help="最大结果数 (默认: 10)")
    parser.add_argument("-r", "--region", default="us-en", help="地区代码 (默认: us-en)")
    parser.add_argument("-s", "--safesearch", choices=["on", "moderate", "off"], default="moderate", help="安全搜索 (默认: moderate)")
    parser.add_argument("--size", choices=["Small", "Medium", "Large", "Wallpaper"], help="图片尺寸")
    parser.add_argument("--color", help="图片颜色 (例: Red, Blue, Green)")
    parser.add_argument("--type", choices=["photo", "clipart", "gif", "transparent", "line"], help="图片类型")
    parser.add_argument("--layout", choices=["Square", "Tall", "Wide"], help="图片布局")
    parser.add_argument("--license", help="图片许可证")

    # 输出选项
    parser.add_argument("-o", "--output", help="保存到文件 (支持 .json 或 .txt)")
    parser.add_argument("--json", action="store_true", help="以JSON格式输出到控制台")
    parser.add_argument("--proxy", help="代理地址 (例: http://127.0.0.1:7890)")
    parser.add_argument("--timeout", type=int, default=10, help="超时时间(秒) (默认: 10)")

    args = parser.parse_args()

    try:
        # 执行搜索
        print(f"🔍 正在使用 DuckDuckGo 搜索图片: {args.query}", file=sys.stderr)

        ddgs = DDGS(proxy=args.proxy, timeout=args.timeout)
        results = ddgs.images(
            query=args.query,
            region=args.region,
            safesearch=args.safesearch,
            max_results=args.max_results,
            size=args.size,
            color=args.color,
            type_image=args.type,
            layout=args.layout,
            license_image=args.license
        )

        # 输出结果
        if args.output:
            # 保存到文件
            output_path = Path(args.output)
            if output_path.suffix == ".json":
                output_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
            else:
                with output_path.open("w", encoding="utf-8") as f:
                    for i, result in enumerate(results, 1):
                        f.write(f"{i}. {result['title']}\n")
                        f.write(f"   图片: {result['image']}\n")
                        f.write(f"   缩略图: {result['thumbnail']}\n")
                        f.write(f"   来源: {result['url']}\n\n")
            print(f"✅ 结果已保存到: {args.output}", file=sys.stderr)
        elif args.json:
            # JSON输出到控制台
            print(json.dumps(results, ensure_ascii=False, indent=2))
        else:
            # 格式化输出到控制台
            print(f"\n{'='*60}", file=sys.stderr)
            print(f"找到 {len(results)} 条结果", file=sys.stderr)
            print(f"{'='*60}\n", file=sys.stderr)

            for i, result in enumerate(results, 1):
                print(f"{i}. {result['title']}")
                print(f"   图片: {result['image']}")
                print(f"   缩略图: {result['thumbnail']}")
                print()

        return 0

    except Exception as e:
        print(f"❌ 错误: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
