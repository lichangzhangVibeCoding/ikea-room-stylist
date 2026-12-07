#!/usr/bin/env python3
"""分区商品预算校验与合计。

用法:
    python3 budget.py items.json
    cat items.json | python3 budget.py -

JSON 结构:
[
  {
    "name": "工作区",
    "items": [
      {"name": "书桌", "qty": 1, "price": 1299.00, "url": "https://..."}
    ]
  }
]
"""
import json, sys


def main():
    src = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "-" else None
    data = json.load(open(src, encoding="utf-8")) if src else json.load(sys.stdin)

    grand = 0.0
    errors = []
    for zone in data:
        subtotal = 0.0
        for it in zone.get("items", []):
            qty = it.get("qty", 1)
            price = it.get("price", 0)
            if not isinstance(qty, int) or qty <= 0:
                errors.append(f"[{zone['name']}] {it.get('name')} 数量非法: {qty}")
            if not isinstance(price, (int, float)) or price < 0:
                errors.append(f"[{zone['name']}] {it.get('name')} 价格非法: {price}")
            if not it.get("url"):
                errors.append(f"[{zone['name']}] {it.get('name')} 缺少官网链接")
            subtotal += qty * price
        zone["subtotal"] = round(subtotal, 2)
        grand += subtotal
        print(f"{zone['name']}: ¥{subtotal:,.2f}  ({len(zone.get('items', []))} 件)")

    print("-" * 32)
    print(f"整套合计: ¥{grand:,.2f}")

    if errors:
        print("\n⚠ 校验问题:")
        for e in errors:
            print("  - " + e)
        sys.exit(1)


if __name__ == "__main__":
    main()
