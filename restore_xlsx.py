#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""还原 Excel：GitHub 内容接口只接受 UTF-8 文本，故 Excel 以 base64 存放。
用法：python3 restore_xlsx.py
"""
import base64, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "Brazil 2027 Financial POS Tender List.xlsx.b64")
DST = os.path.join(HERE, "Brazil 2027 Financial POS Tender List.xlsx")

def main():
    if not os.path.exists(SRC):
        print(f"未找到 {SRC}", file=sys.stderr); sys.exit(1)
    raw = open(SRC, "r", encoding="utf-8").read().strip()
    data = base64.b64decode(raw)
    with open(DST, "wb") as f:
        f.write(data)
    print(f"已还原：{DST}（{len(data)/1024:.1f} KB）")

if __name__ == "__main__":
    main()
