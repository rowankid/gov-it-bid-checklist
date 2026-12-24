#!/usr/bin/env python3
"""
零依赖政企信息化招标文件红线快速扫描工具（支持 .txt / .md / .docx）
用法：
    python3 scripts/quick_redline_scan.py <tender_file> [--rules checklists/bid-redlines.json]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

SEVERITY_ORDER = {"HIGH": 0, "MEDIUM": 1, "INFO": 2}


def extract_text(file_path: Path) -> str:
    suffix = file_path.suffix.lower()
    if suffix == ".docx":
        with zipfile.ZipFile(file_path, "r") as zf:
            xml_bytes = zf.read("word/document.xml")
        root = ET.fromstring(xml_bytes)
        paragraphs: list[str] = []
        for elem in root.iter():
            if elem.tag.endswith("}p"):
                texts = [t.text for t in elem.iter() if t.tag.endswith("}t") and t.text]
                if texts:
                    paragraphs.append("".join(texts))
        return "\n".join(paragraphs)
    return file_path.read_text(encoding="utf-8", errors="ignore")


def scan_text(text: str, rules: list[dict]) -> list[dict]:
    findings: list[dict] = []
    lines = text.splitlines()
    for rule in rules:
        hits: list[dict] = []
        for line_no, line in enumerate(lines, start=1):
            for pat in rule["patterns"]:
                m = re.search(pat, line)
                if m:
                    snippet = line.strip()
                    if len(snippet) > 120:
                        start = max(0, m.start() - 30)
                        end = min(len(snippet), m.end() + 50)
                        snippet = "..." + snippet[start:end] + "..."
                    hits.append({"line": line_no, "matched": m.group(0), "snippet": snippet})
                    break
        if hits:
            findings.append({
                "id": rule["id"],
                "severity": rule["severity"],
                "category": rule["category"],
                "name": rule["name"],
                "advice": rule["advice"],
                "count": len(hits),
                "samples": hits[:3],
            })
    findings.sort(key=lambda x: (SEVERITY_ORDER.get(x["severity"], 9), -x["count"]))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="政企信息化招标文件红线快速扫描器")
    parser.add_argument("file", type=Path, help="招标文件路径（.txt / .md / .docx）")
    parser.add_argument(
        "--rules",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "checklists" / "bid-redlines.json",
        help="红线规则 JSON 路径",
    )
    args = parser.parse_args()

    if not args.file.exists():
        print(f"错误：找不到文件 {args.file}", file=sys.stderr)
        return 1

    rules_data = json.loads(args.rules.read_text(encoding="utf-8"))
    text = extract_text(args.file)
    findings = scan_text(text, rules_data["rules"])

    print(f"# 招标文件红线初筛报告：`{args.file.name}`\n")
    print(f"- 文本字符数：{len(text)}")
    print(f"- 命中规则数：**{len(findings)}**（HIGH: {sum(1 for f in findings if f['severity']=='HIGH')} / MEDIUM: {sum(1 for f in findings if f['severity']=='MEDIUM')} / INFO: {sum(1 for f in findings if f['severity']=='INFO')}）\n")
    if not findings:
        print("未命中预设高频红线（仍建议人工复核实质性条款与评分细则）。")
        return 0

    for f in findings:
        print(f"## [{f['severity']}] {f['id']} {f['name']}（{f['category']}，命中 {f['count']} 处）")
        for s in f["samples"]:
            print(f"- 第 {s['line']} 行（`{s['matched']}`）：{s['snippet']}")
        print(f"- **建议应对**：{f['advice']}\n")

    print("---")
    print("> 如需完整四维排雷报告 + GB/T 28035 活公式功能点造价 Excel + 48h 技术标全案，见：https://blog.luowq.cn/ai-tool-lab/services/bid-sprint.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
