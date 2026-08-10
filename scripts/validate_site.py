#!/usr/bin/env python3
"""确定性检查发布所需页面、主体事实、链接和禁止的占位内容。"""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
PAGES = [ROOT / "index.html", ROOT / "privacy/index.html", ROOT / "support/index.html"]
REQUIRED = ["dylan120liu@gmail.com", "© 2026 Dylan Liu", "Client Memory"]
FORBIDDEN_PHRASES = ["example.com", "lorem ipsum", "cloud sync", "online booking"]
FORBIDDEN_MARKERS = [r"\bTODO\b", r"\[REPLACE[^\]]*\]", r"\{\{[^}]+\}\}"]


def main() -> int:
    """返回非零状态以阻止缺页、占位、绝对本地路径或错误链接进入公开发布。"""
    failures: list[str] = []
    for page in PAGES:
        if not page.is_file():
            failures.append(f"缺少页面: {page.relative_to(ROOT)}")
            continue
        text = page.read_text(encoding="utf-8")
        for value in REQUIRED:
            if value not in text:
                failures.append(f"{page.relative_to(ROOT)} 缺少: {value}")
        for value in FORBIDDEN_PHRASES:
            if value.lower() in text.lower():
                failures.append(f"{page.relative_to(ROOT)} 包含禁止内容: {value}")
        for marker in FORBIDDEN_MARKERS:
            if re.search(marker, text, flags=re.IGNORECASE):
                failures.append(f"{page.relative_to(ROOT)} 包含占位标记: {marker}")
        if re.search(r"(?:/Users/|/Volumes/|file://|private/tmp)", text):
            failures.append(f"{page.relative_to(ROOT)} 暴露本地绝对路径")
    if not (ROOT / "styles.css").is_file():
        failures.append("缺少 styles.css")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print("站点验证通过：3 个页面、主体事实、占位与本地路径检查均通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
