#!/usr/bin/env python3
"""檢查資料檔、樣張與文件是否一致。有任何問題就以非零狀態結束。

檢查項目：
  1. 資料檔結構：編號連續、必要欄位、標籤值在允許清單內、similar_to 指到存在的編號
  2. 每個風格都有 html／jpg／png／縮圖（沒有樣張的條目要在資料檔寫明 sample_exempt）
  3. 樣張上的頁碼寫成 NN／<風格總數>，總數由資料檔筆數推得
  4. 色票：資料檔的 palette 與 HTML 圖例一致；每個色碼在 PNG 裡至少有 20 個完全相同的像素
  5. 產生的文件沒有過期（重新產生後與現有檔案相同）
  6. 掃描 email、token、社群連結、絕對路徑
  7. 建議字體資料（data/fonts.json）：必要欄位、搭配引用存在的字型、官方來源為 http(s) 連結；repo 內不可有字型檔

用法：python3 scripts/check.py            全部檢查（色票檢查需要 Pillow）
      python3 scripts/check.py --no-image 略過色票像素檢查
      python3 scripts/check.py --verbose  多列出提示項目
只用 Python 3 標準庫；色票檢查另外需要 Pillow（pip install pillow）。
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

ROOT = build.ROOT
MIN_PIXELS = 20
errors = []
VERBOSE = "--verbose" in sys.argv
notes = []


def err(msg):
    errors.append(msg)


def stems_of(s):
    return [x["stem"] for x in s["samples"]]


def legend(html):
    """從樣張 HTML 取出圖例色票：[(角色, #HEX)]。"""
    found = re.findall(r'<i class="sw"[^>]*?data-k="色票 ([^"]*)"[^>]*?data-v="(#[0-9A-Fa-f]{6})"', html)
    if not found:  # 少數樣張用另一種小圖例
        found = re.findall(r"</i>([^<#]*?)\s*(#[0-9A-Fa-f]{6})</span>", html)
    return [(r, h.upper()) for r, h in found]


def check_structure(data):
    styles = data["styles"]
    ids = [s["id"] for s in styles]
    if ids != list(range(1, len(styles) + 1)):
        err("編號不連續：應為 1 到 %d" % len(styles))
    vocab = data["tags"]
    for s in styles:
        i = s["id"]
        for k in ("name", "palette", "similar_to", "samples", "tags"):
            if k not in s:
                err("%02d 缺欄位 %s" % (i, k))
        if "prompt" not in s and "prompt_raw" not in s:
            err("%02d 沒有提示詞（prompt 或 prompt_raw）" % i)
        for k, allowed in vocab.items():
            if s.get("tags", {}).get(k) not in allowed:
                err("%02d 標籤 %s=%r 不在清單 %s" % (i, k, s.get("tags", {}).get(k), allowed))
        for j in s.get("similar_to", []):
            if j not in ids or j == i:
                err("%02d similar_to 含無效編號 %s" % (i, j))
        if s.get("similar_to") and not s.get("difference"):
            err("%02d 有 similar_to 但沒有 difference" % i)
        notes_text = s.get("notes", "")
        for piece in re.findall(r"與[^。]*?的差別：[^。]*。?", s.get("difference", "")):
            if piece not in notes_text:
                err("%02d difference 與說明欄的原文不同" % i)
        if "merged_into" in s and s["merged_into"] not in ids:
            err("%02d merged_into 無效" % i)
        total = len(styles)
    return total


def check_files(data):
    extras = set(data.get("extras", []))
    expected = set()
    exempt = []
    for s in data["styles"]:
        if not s["samples"]:
            if s.get("sample_exempt"):
                exempt.append(s["id"])
            else:
                err("%02d 沒有樣張，也沒有 sample_exempt" % s["id"])
        for stem in stems_of(s):
            for rel in ("html/%s.html" % stem, "samples-html/%s.jpg" % stem,
                        "samples-html/png/%s.png" % stem, "thumbs/%s.jpg" % stem):
                expected.add(rel)
                if not (ROOT / rel).is_file():
                    err("%02d 缺檔：%s" % (s["id"], rel))
    for e in extras:
        expected.add("samples-html/%s.jpg" % e)
        if not (ROOT / ("samples-html/%s.jpg" % e)).is_file():
            err("缺檔：samples-html/%s.jpg" % e)
    for folder, pattern in (("html", "*.html"), ("samples-html", "*.jpg"),
                            ("samples-html/png", "*.png"), ("thumbs", "*.jpg")):
        for p in sorted((ROOT / folder).glob(pattern)):
            rel = p.relative_to(ROOT).as_posix()
            if rel not in expected:
                err("資料檔沒有登記的檔案：%s" % rel)
    if exempt:
        notes.append("沒有樣張的條目（資料檔已註明）：%s" % "、".join("%02d" % i for i in exempt))


def check_labels(data, total):
    checked = 0
    exempt = []
    pat = re.compile(r"(?<![\d／])(\d{1,3})／(\d{2,3})(?!\d)")
    for s in data["styles"]:
        for x in s["samples"]:
            stem = x["stem"]
            path = ROOT / "html" / (stem + ".html")
            if not path.is_file():
                continue
            if x.get("no_page_label"):
                exempt.append(stem)
                continue
            num = build.sample_number(stem)
            html = path.read_text(encoding="utf-8")
            mine = [(int(a), b) for a, b in pat.findall(html) if int(a) == num]
            if not mine:
                err("%s 找不到頁碼 %02d／%d" % (stem, num, total))
                continue
            for _, b in mine:
                if b != "%d" % total and int(b) != total:
                    err("%s 頁碼寫成 %02d／%s，應為 %02d／%d" % (stem, num, b, num, total))
            checked += 1
    notes.append("頁碼：檢查 %d 張（總數 %d），略過 %d 張無頁碼樣張（%s）" % (checked, total, len(exempt), "、".join(exempt)))


def check_palette(data, use_image):
    from collections import Counter  # noqa: F401
    Image = None
    if use_image:
        try:
            from PIL import Image  # type: ignore
        except ImportError:
            err("色票像素檢查需要 Pillow（pip install pillow），或加 --no-image 略過")
            use_image = False
    n_hex = n_ok = 0
    doc_only = []
    for s in data["styles"]:
        want = {}
        for p in s["palette"]:
            if not re.fullmatch(r"#[0-9A-F]{6}", p["hex"]):
                err("%02d 色碼格式錯誤：%s（要大寫 #RRGGBB）" % (s["id"], p["hex"]))
            want.setdefault(p["hex"], set()).add(p["role"])
        legends = set()
        for stem in stems_of(s):
            path = ROOT / "html" / (stem + ".html")
            if not path.is_file():
                continue
            leg = legend(path.read_text(encoding="utf-8"))
            if not leg:
                err("%s 的 HTML 找不到色票圖例" % stem)
            for role, h in leg:
                legends.add(h)
                if h not in want:
                    err("%s 圖例色碼 %s（%s）不在資料檔 palette" % (stem, h, role))
                elif role not in want[h]:
                    err("%s 圖例角色「%s」不在資料檔 palette 對 %s 的角色 %s" % (stem, role, h, sorted(want[h])))
            if use_image and Image is not None:
                png = ROOT / "samples-html" / "png" / (stem + ".png")
                if not png.is_file():
                    continue
                im = Image.open(png).convert("RGB")
                counts = {}
                for c, rgb in im.getcolors(im.size[0] * im.size[1]):
                    counts["#%02X%02X%02X" % rgb] = c
                for role, h in leg:
                    n_hex += 1
                    if counts.get(h, 0) >= MIN_PIXELS:
                        n_ok += 1
                    else:
                        err("%s 色碼 %s（%s）在 PNG 只有 %d 個相同像素（需 ≥%d）"
                            % (stem, h, role, counts.get(h, 0), MIN_PIXELS))
        for h in want:
            if s["samples"] and h not in legends:
                err("%02d palette 的 %s 沒有出現在樣張圖例" % (s["id"], h))
        # 文件中寫出的色碼必須在 palette 內
        for h in re.findall(r"#[0-9A-Fa-f]{6}", s.get("palette_note", "")):
            if s["samples"] and h.upper() not in want:
                doc_only.append((s["id"], h.upper()))
    if doc_only:
        notes.append("提示：%d 個風格的配色欄寫了樣張色票以外的色碼（候選色或說明用色，共 %d 個），不算錯誤；加 --verbose 列出"
                     % (len({i for i, _ in doc_only}), len(doc_only)))
        if VERBOSE:
            for i, h in doc_only:
                notes.append("  %02d %s" % (i, h))
    if use_image:
        notes.append("色票像素：驗證 %d 個色碼，通過 %d，錯誤 %d" % (n_hex, n_ok, n_hex - n_ok))
    else:
        notes.append("色票像素：略過")


def check_docs_fresh(data):
    for name, text in build.outputs(data).items():
        path = ROOT / name
        if not path.is_file():
            err("缺少產生檔：%s（請執行 python3 scripts/build.py）" % name)
        elif path.read_text(encoding="utf-8") != text:
            err("%s 與資料檔不同步（請執行 python3 scripts/build.py；不要直接改產生檔）" % name)
    # 索引連結的錨點要真的存在
    doc = (ROOT / build.STYLES_DOC).read_text(encoding="utf-8") if (ROOT / build.STYLES_DOC).is_file() else ""
    anchors = {build.slug(h) for h in re.findall(r"(?m)^## (.+)$", doc)}
    for s in data["styles"]:
        a = build.anchor(data, s).split("#", 1)[1]
        if a not in anchors:
            err("%02d 索引連結的錨點 #%s 在風格文件找不到" % (s["id"], a))


FONT_BIN_EXT = {".ttf", ".otf", ".woff", ".woff2", ".eot", ".ttc"}
FONT_REQUIRED = ("id", "name_zh", "name_en", "category", "suggested_use",
                 "source_page", "weights_official", "license")
LICENSE_REQUIRED = ("name", "checked_on", "official_source", "official_says")
PAIRING_REQUIRED = ("id", "name", "zh_font", "en_font", "suggested_use")


def check_fonts(fonts):
    for k in ("updated", "source_note", "pairing_principle", "license_common",
              "fonts", "pairings"):
        if k not in fonts:
            err("fonts.json 缺欄位 %s" % k)
    items = fonts.get("fonts") or []
    pairings = fonts.get("pairings") or []
    ids = [f.get("id") for f in items]
    if len(ids) != len(set(ids)):
        err("fonts.json 有重複的字型 id")
    if len(items) < 1:
        err("fonts.json 沒有字型")
    for i, f in enumerate(items, 1):
        for k in FONT_REQUIRED:
            if not f.get(k):
                err("字型第 %d 筆缺欄位 %s" % (i, k))
        page = f.get("source_page", "")
        if page and not page.startswith("https://"):
            err("字型 %s 的 source_page 不是 https 連結" % f.get("id"))
        for u in f.get("also_pages") or []:
            if not u.startswith("https://"):
                err("字型 %s 的 also_pages 含非 https 連結" % f.get("id"))
        lic = f.get("license") or {}
        for k in LICENSE_REQUIRED:
            if not lic.get(k):
                err("字型 %s 的 license 缺 %s" % (f.get("id"), k))
        if not lic.get("official_says") or lic.get("official_says") == "查不到":
            notes.append("提示：字型 %s 的官方授權寫成「查不到」或空白" % f.get("id"))
    pids = [p.get("id") for p in pairings]
    if pids != list(range(1, len(pairings) + 1)):
        err("fonts.json 搭配編號應為 1 到 %d" % len(pairings))
    for p in pairings:
        for k in PAIRING_REQUIRED:
            if k not in p or p[k] in (None,):
                err("搭配 %s 缺欄位 %s" % (p.get("id"), k))
        for key in ("zh_font", "en_font"):
            if p.get(key) not in ids:
                err("搭配 %s 的 %s=%r 不在字型清單" % (p.get("id"), key, p.get(key)))
    # 不把字型檔放進 repo
    skipped = {".git"}
    found_bin = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or any(part in skipped for part in path.relative_to(ROOT).parts):
            continue
        if path.suffix.lower() in FONT_BIN_EXT:
            found_bin.append(path.relative_to(ROOT).as_posix())
    for rel in found_bin:
        err("不應把字型檔放進 repo：%s" % rel)
    notes.append("建議字體：%d 套字型、%d 組搭配" % (len(items), len(pairings)))


# ---------- 掃描 ----------
def pat(*parts):
    return re.compile("".join(parts))


SCANS = [
    ("email", pat(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("token", pat(r"(?i)(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|",
                  r"xox[abprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}|",
                  r"(api[_-]?key|secret|passw(or)?d|access[_-]?token|bearer)\s*[:=]\s*\S{8,})")),
    ("社群連結", pat(r"(?i)(threads\.(net|com)|instagram\.com|facebook\.com|fb\.com|fb\.me|",
                 r"(?<![A-Za-z0-9.-])x\.com|twitter\.com|t\.co/)")),
    ("絕對路徑", pat(r"(/work", r"space\b|/ho", r"me/[A-Za-z]|/Us", r"ers/[A-Za-z]|/tmp/|[A-Z]:\\\\Users)")),
]
SKIP_DIRS = {".git"}
TEXT_EXT = {".md", ".html", ".json", ".py", ".txt", ".yml", ".yaml", ".gitignore", ""}


def scan_files():
    me = Path(__file__).resolve()
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            continue
        if p.resolve() == me or p.suffix.lower() not in TEXT_EXT or p.name == "LICENSE":
            continue
        yield p


def check_scan():
    n = 0
    for p in scan_files():
        n += 1
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = p.relative_to(ROOT).as_posix()
        for label, rx in SCANS:
            for m in rx.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                err("掃描（%s）%s:%d：%s" % (label, rel, line, m.group(0)[:40]))
    notes.append("掃描：%d 個文字檔，項目 email／token／社群連結／絕對路徑" % n)


def main(argv):
    use_image = "--no-image" not in argv
    data = build.load()
    fonts = build.load_fonts()
    total = check_structure(data)
    check_files(data)
    check_labels(data, total)
    check_palette(data, use_image)
    check_docs_fresh(data)
    check_fonts(fonts)
    check_scan()
    nsample = sum(len(s["samples"]) for s in data["styles"])
    print("風格 %d 種，樣張 %d 張" % (total, nsample))
    for n in notes:
        print(n)
    if errors:
        print("\n發現 %d 個問題：" % len(errors))
        for e in errors:
            print(" - " + e)
        return 1
    print("全部通過")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
