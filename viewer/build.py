"""sample.ttl / sample2.ttl を埋め込んだ viewer/index.html を生成する。

使い方: python3 viewer/build.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATASETS = [
    ("sample2.ttl", "碑文データの計量分析（sample2）"),
    ("sample.ttl", "小規模共同体と庇護関係（sample）"),
]

blocks = []
for name, title in DATASETS:
    ttl = (HERE.parent / name).read_text(encoding="utf-8")
    if "</script" in ttl.lower():
        raise SystemExit(f"{name}: </script を含むため埋め込めません")
    blocks.append(f'<script type="text/turtle" data-t="{title}">\n{ttl}\n</script>')

html = (HERE / "template.html").read_text(encoding="utf-8")
assert html.count("/*DATA*/") == 1
(HERE / "index.html").write_text(html.replace("/*DATA*/", "\n".join(blocks)), encoding="utf-8")
print("viewer/index.html を生成しました")
