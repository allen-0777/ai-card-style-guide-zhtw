#!/usr/bin/env python3
"""由 data/styles.json 產生文件。

產生的檔案：
  README.md                  （樣張縮圖表與數量）
  styles/graphic-cards.md    （風格文件）
  prompts/graphic-cards.md   （提示詞與風格對照表）
  docs/index-by-tag.md       （依類型索引）

用法：python3 scripts/build.py          寫入檔案
      python3 scripts/build.py --stdout 只檢查能不能產生，不寫檔
只用 Python 3 標準庫。路徑都相對於專案根目錄。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "styles.json"
TPL = ROOT / "data" / "templates"

# 風格文件表格列的欄位名稱（資料檔欄位 -> 文件中的列名）
ROW_LABELS = {
    "layout": "版面",
    "palette_note": "配色",
    "palette_typography": "配色／字體",
    "typography": "字體",
    "rhythm": "節奏",
    "use_cases": "適用場景（整理者建議）",
    "source": "來源",
    "notes": "說明",
    "candidates": "候選",
    "result": "結果",
    "features": "特徵",
}
DEFAULT_ROW_ORDER = ["layout", "palette_note", "palette_typography", "typography",
                     "rhythm", "use_cases", "source", "notes"]
STYLES_DOC = "styles/graphic-cards.md"


def load():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def read_tpl(name):
    return (TPL / name).read_text(encoding="utf-8")


def sample_number(stem):
    return int(re.match(r"\d+", stem).group())


def all_samples(data):
    out = []
    for s in data["styles"]:
        out.extend(s["samples"])
    return sorted(out, key=lambda x: sample_number(x["stem"]))  # 穩定排序：同編號維持資料檔順序


def fill(text, data):
    count = len(data["styles"])
    max_sample = max(sample_number(x["stem"]) for x in all_samples(data))
    return (text.replace("{{count}}", str(count))
                .replace("{{max_id}}", str(max(s["id"] for s in data["styles"])))
                .replace("{{max_sample}}", str(max_sample)))


# ---------- README ----------
def gallery(data):
    cells = []
    for x in all_samples(data):
        stem, cap = x["stem"], x["caption"]
        cells.append(
            '<td align="center" width="33%%"><a href="samples-html/%s.jpg">'
            '<img src="thumbs/%s.jpg" width="100%%" alt="%s"></a><br><sub>%s</sub></td>'
            % (stem, stem, cap, cap))
    while len(cells) % 3:
        cells.append('<td width="33%"></td>')
    rows = ["<tr>\n" + "\n".join(cells[i:i + 3]) + "\n</tr>\n" for i in range(0, len(cells), 3)]
    return "<table>\n" + "".join(rows) + "</table>\n"


def build_readme(data):
    text = read_tpl("readme.md").replace("{{gallery}}", gallery(data))
    return fill(text, data)


# ---------- 風格文件 ----------
def doc_owner_entries(data):
    """風格文件的條目：每個風格一條，但被合併的（merged_into）不單獨成條。"""
    return [s for s in data["styles"] if "merged_into" not in s]


def doc_number(s):
    return s.get("doc_number", s["id"])


def doc_title(s):
    return s.get("doc_title", s["name"])


def build_styles(data):
    out = [fill(read_tpl("styles-head.md"), data)]
    for s in doc_owner_entries(data):
        keys = s.get("doc_rows") or [k for k in DEFAULT_ROW_ORDER if k in s]
        lines = ["## %d. %s\n\n" % (doc_number(s), doc_title(s)),
                 "| 項目 | 內容 |\n|---|---|\n"]
        for k in keys:
            lines.append("| %s | %s |\n" % (ROW_LABELS[k], s[k]))
        lines.append("\n")
        if "doc_after" in s:
            lines.append(fill(s["doc_after"], data))
        out.append("".join(lines))
    out.append(read_tpl("styles-tail.md"))
    return "".join(out)


# ---------- 提示詞文件 ----------
def build_prompts(data):
    out = [fill(read_tpl("prompts-head.md"), data)]
    for s in data["styles"]:
        out.append("## %d. %s\n\n" % (s["id"], s["name"]))
        if "prompt_raw" in s:
            out.append("\n".join(s["prompt_raw"]))
            continue
        p = s["prompt"]
        meta = ["- 畫面比例：" + p["ratio"], "- 適用工具：" + p["tool"], "- " + p["decides"]]
        meta += ["  - " + o for o in p["options"]]
        if "copy_note" in p:
            meta.append("- 示意圖文案：" + p["copy_note"])
        out.append("\n".join(meta) + "\n\n### 貼給 Codex 的提示詞\n\n```\n"
                   + "\n".join(p["text"]) + "\n```\n\n---\n\n")
    out.append(read_tpl("prompts-mid.md"))
    out.append(read_tpl("prompts-compare-head.md"))
    out.append("| 風格名稱 | 一句話特徵 | 建議場景 |\n|---|---|---|\n")
    for s in data["styles"]:
        if "compare" in s:
            c = s["compare"]
            out.append("| %s | %s | %s |\n" % (s["name"], c["feature"], c["scene"]))
    return "".join(out)


# ---------- 依類型索引 ----------
def slug(heading):
    """GitHub 標題錨點：小寫、去掉標點、空白改連字號。"""
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def anchor(data, s):
    owner = s
    if "merged_into" in s:
        owner = next(x for x in data["styles"] if x["id"] == s["merged_into"])
    return "../%s#%s" % (STYLES_DOC, slug("%d. %s" % (doc_number(owner), doc_title(owner))))


def build_index(data):
    labels = data["tag_labels"]
    order = [("skeleton", "purpose"), ("density", "tone")]
    out = ["# 依類型找\n\n",
           "每種風格有四個標籤：版面骨架、適合用途、資訊密度、色彩方向。"
           "下面依標籤列出風格，點名稱到風格文件，點「樣張」看圖。"
           "本檔由 `scripts/build.py` 依 `data/styles.json` 產生，請改資料檔，不要直接改這個檔。\n\n"]
    out.append("共 %d 種風格。\n\n" % len(data["styles"]))
    out.append("目錄：" + "、".join("[%s](#%s)" % (labels[k], slug(labels[k])) for k in
                                  ("skeleton", "purpose", "density", "tone")) + "\n\n")
    for key in ("skeleton", "purpose", "density", "tone"):
        out.append("## %s\n\n" % labels[key])
        for tag in data["tags"][key]:
            members = [s for s in data["styles"] if s["tags"][key] == tag]
            title = tag + ("密度" if key == "density" else "")
            out.append("### %s（%d）\n\n" % (title, len(members)))
            for s in members:
                line = "- %02d [%s](%s)" % (s["id"], s["name"], anchor(data, s))
                links = ["[樣張](../samples-html/%s.jpg)" % x["stem"] for x in s["samples"]]
                if len(links) > 1:
                    links = ["[樣張 %d](../samples-html/%s.jpg)" % (i + 1, x["stem"])
                             for i, x in enumerate(s["samples"])]
                if links:
                    line += "　" + "　".join(links)
                out.append(line + "\n")
            out.append("\n")
    return "".join(out).rstrip("\n") + "\n"


def outputs(data):
    return {
        "README.md": build_readme(data),
        STYLES_DOC: build_styles(data),
        "prompts/graphic-cards.md": build_prompts(data),
        "docs/index-by-tag.md": build_index(data),
    }


def main(argv):
    data = load()
    outs = outputs(data)
    if "--stdout" in argv:
        for name, text in outs.items():
            print("%s: %d 行" % (name, text.count("\n")))
        return 0
    for name, text in outs.items():
        path = ROOT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print("寫入 %s" % name)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
