#!/usr/bin/env python3
"""Apply the Xiaohe Flypy overlay to an X2M7/trime checkout."""

from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SHARED = ROOT / "app" / "src" / "main" / "assets" / "shared"


def copy(name: str, dest_name: str | None = None) -> None:
    src = HERE / name
    dst = SHARED / (dest_name or name)
    if not src.is_file():
        sys.exit(f"missing overlay file: {src}")
    shutil.copyfile(src, dst)
    print(f"copy {src.name} -> {dst.relative_to(ROOT)}")


copy("double_pinyin_flypy.schema.yaml")
copy("trime.custom.yaml")
copy("trime.custom.yaml", "tongwenfeng.trime.custom.yaml")

# 1) Make the built-in T9 schema default to simplified output.
t9 = SHARED / "luna_pinyin_t9.schema.yaml"
text = t9.read_text(encoding="utf-8")
old = "  - name: simplification\n    states: [ 漢字, 汉字 ]"
new = "  - name: simplification\n    reset: 1\n    states: [ 漢字, 汉字 ]"
if old in text:
    t9.write_text(text.replace(old, new, 1), encoding="utf-8")
    print("patched luna_pinyin_t9: simplification reset 1")
elif new in text:
    print("luna_pinyin_t9 already defaults to simplified")
else:
    print("warning: simplification switch not found in luna_pinyin_t9.schema.yaml", file=sys.stderr)

# 2) Add double_pinyin_flypy to the schema list the app writes on first run.
kt = ROOT / "app/src/main/java/com/osfans/trime/core/data/UserDataManager.kt"
text = kt.read_text(encoding="utf-8")
if "double_pinyin_flypy" in text:
    print("UserDataManager already includes double_pinyin_flypy")
else:
    match = re.search(r"^(\s*)- schema: luna_pinyin_t9\s*$", text, re.MULTILINE)
    if not match:
        sys.exit("anchor '- schema: luna_pinyin_t9' not found in UserDataManager.kt")
    indent = match.group(1)
    insert = f"{indent}- schema: double_pinyin_flypy\n"
    text = text[: match.end()] + "\n" + insert + text[match.end() + 1 :]
    kt.write_text(text, encoding="utf-8")
    print("patched UserDataManager schema list")
