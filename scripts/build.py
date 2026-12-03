#!/usr/bin/env python3
"""由 data/styles.json 產生文件。

產生的檔案：
  README.md                  （樣張縮圖表與數量、建議字體摘要）
  styles/graphic-cards.md    （風格文件）
  prompts/graphic-cards.md   （提示詞與風格對照表）
  docs/index-by-tag.md       （依類型索引）
  docs/suggested-fonts.md    （建議字體與中英搭配，來自 data/fonts.json）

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
FONTS_DATA = ROOT / "data" / "fonts.json"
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


def load_fonts():
    with open(FONTS_DATA, encoding="utf-8") as f:
        return json.load(f)


def font_by_id(fonts, fid):
    for item in fonts["fonts"]:
        if item["id"] == fid:
            return item
    raise KeyError("找不到字型 id：%s" % fid)


def font_label(item, weight=""):
    name = item["name_zh"]
    if item["name_en"] and item["name_en"] != item["name_zh"]:
        name = "%s（%s）" % (item["name_zh"], item["name_en"])
    if weight:
        name += " " + weight
    return name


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


def build_fonts_section(fonts):
    """README 的建議字體摘要。"""
    lines = [
        "## 建議字體\n\n",
        "做圖卡、封面或影片字幕時，可參考下列免費開源字型與中英搭配。",
        "這是整理者建議，不是替本目錄既有風格指定「官方用字」。",
        "完整授權說明與核對來源見 [建議字體](docs/suggested-fonts.md)。\n\n",
        fonts["source_note"] + "\n\n",
        ("多數可在 [Google Fonts](%s) 免費下載；霞鶩文楷與 jf open 粉圓的來源貼文指向 GitHub，兩者目前也已上架 Google Fonts。\n\n"
         % fonts["google_fonts_home"]) if fonts.get("google_fonts_home") else "",
        "搭配原則：" + fonts["pairing_principle"] + "\n\n",
        "### 8 套字型\n\n",
        "| 名稱 | 類型 | 建議用途 | 來源 |\n|---|---|---|---|\n",
    ]
    for item in fonts["fonts"]:
        src = "[官方頁](%s)" % item["source_page"]
        also = item.get("also_pages") or []
        if also:
            src += "、" + "、".join("[其他官方頁](%s)" % u for u in also)
        lines.append("| %s | %s | %s | %s |\n" % (
            font_label(item), item["category"], item["suggested_use"], src))
    lines += [
        "\n### 8 組中英搭配\n\n",
        "| 名稱 | 中文 | 英文 | 建議用途 |\n|---|---|---|---|\n",
    ]
    for p in fonts["pairings"]:
        zh = font_label(font_by_id(fonts, p["zh_font"]), p.get("zh_weight") or "")
        en = font_label(font_by_id(fonts, p["en_font"]), p.get("en_weight") or "")
        lines.append("| %s | %s | %s | %s |\n" % (
            p["name"], zh, en, p["suggested_use"]))
    lines.append(
        "\n本目錄不附上字型檔。文件內容以 CC BY 4.0 授權；字型本身授權以各官方頁為準"
        "（本次核對皆為 SIL OFL 1.1），與本目錄授權分開。\n"
    )
    return "".join(lines)


def build_fonts_doc(fonts):
    """完整建議字體頁。"""
    out = [
        "# 建議字體\n\n",
        "本檔由 `scripts/build.py` 依 `data/fonts.json` 產生，請改資料檔，不要直接改這個檔。\n\n",
        "這是整理者建議的免費開源字型與中英搭配，方便做圖卡、封面與影片字幕時參考。",
        "不是替本目錄既有風格指定「官方用字」，實際選字請依畫面氣氛自行判斷，",
        "並以各字型官方授權為準。本目錄不附上字型檔，也不轉載社群貼文連結或截圖。\n\n",
        "## 來源與原則\n\n",
        fonts["source_note"] + "\n\n",
        "搭配原則：" + fonts["pairing_principle"] + "\n\n",
        ("多數可在 [Google Fonts](%s) 免費下載；霞鶩文楷與 jf open 粉圓的來源貼文指向 GitHub，兩者目前也已上架 Google Fonts。\n\n"
         % fonts["google_fonts_home"]) if fonts.get("google_fonts_home") else "",
        "中文標題可用較粗的字重，英文再補一行較細的字。請用自己的文案，不要照搬他人範例句。\n\n",
        "## 授權說明\n\n",
        fonts["license_common"] + "\n\n",
        "核對日期：%s。\n\n" % fonts["updated"],
        "## 8 套字型\n\n",
    ]
    for item in fonts["fonts"]:
        title = font_label(item)
        out.append("### %s\n\n" % title)
        out.append("| 項目 | 內容 |\n|---|---|\n")
        out.append("| 類型 | %s |\n" % item["category"])
        out.append("| 建議用途 | %s |\n" % item["suggested_use"])
        if item.get("weights_in_source"):
            w = "、".join(item["weights_in_source"])
            if item.get("weights_in_source_note"):
                w += "（%s）" % item["weights_in_source_note"]
            out.append("| 來源貼文列出的字重 | %s |\n" % w)
        out.append("| 官方字重（核對時） | %s |\n" % item["weights_official"])
        pages = [item["source_page"]] + list(item.get("also_pages") or [])
        out.append("| 官方來源 | %s |\n" % "、".join("[%s](%s)" % (u, u) for u in pages))
        lic = item["license"]
        out.append("| 授權 | %s |\n" % lic["name"])
        out.append("| 核對日期 | %s |\n" % lic["checked_on"])
        out.append("| 官方怎麼寫 | %s |\n" % lic["official_says"])
        out.append("\n")
    out += [
        "## 8 組中英搭配\n\n",
        "來源貼文為每組標了建議用途；各張圖沒有個別下載連結，下載請用上一節官方頁。",
        "來源亦寫這些搭配所用字型皆為 SIL OFL，仍以各官方頁為準。\n\n",
        "| 名稱 | 中文 | 英文 | 建議用途 | 備註 |\n|---|---|---|---|---|\n",
    ]
    for p in fonts["pairings"]:
        zh = font_label(font_by_id(fonts, p["zh_font"]), p.get("zh_weight") or "")
        en = font_label(font_by_id(fonts, p["en_font"]), p.get("en_weight") or "")
        note = p.get("en_weight_note") or p.get("note") or ""
        out.append("| %s | %s | %s | %s | %s |\n" % (
            p["name"], zh, en, p["suggested_use"], note))
    out.append("\n")
    return "".join(out)


def build_readme(data, fonts):
    text = (read_tpl("readme.md")
            .replace("{{gallery}}", gallery(data))
            .replace("{{fonts_section}}", build_fonts_section(fonts)))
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


def outputs(data, fonts=None):
    if fonts is None:
        fonts = load_fonts()
    return {
        "README.md": build_readme(data, fonts),
        STYLES_DOC: build_styles(data),
        "prompts/graphic-cards.md": build_prompts(data),
        "docs/index-by-tag.md": build_index(data),
        "docs/suggested-fonts.md": build_fonts_doc(fonts),
    }


def main(argv):
    data = load()
    fonts = load_fonts()
    outs = outputs(data, fonts)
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
