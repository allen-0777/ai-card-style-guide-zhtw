# 如何貢獻

歡迎用 Issue 或 Pull Request 補充風格、修正錯誤或改善提示詞。

## 新增一種風格
風格資料集中在 `data/styles.json`，README 縮圖表、風格文件、提示詞文件與依類型索引都由它產生。建議字體與中英搭配集中在 `data/fonts.json`，會產生 `docs/suggested-fonts.md` 與 README「建議字體」章節。

1. 在 `data/styles.json` 的 `styles` 末尾加一筆，照相鄰條目填欄位：名稱、版面、配色、字體、節奏、適用場景、提示詞、樣張檔名與說明、色票（palette）和四個標籤。標籤值要在檔案開頭的 `tags` 清單內。看不到或查不到的就寫「查不到」，不要編造。提示詞的文案與角色必須原創。
2. 把樣張放進 `html/`、`samples-html/`（jpg）、`samples-html/png/`、`thumbs/`。樣張頁碼寫成 `NN／風格總數`，圖例用 `色票 角色` 的格式，色碼要和 palette 一致。
3. 執行 `python3 scripts/build.py` 重新產生文件，再執行 `python3 scripts/check.py` 檢查，兩個都過再送出。不要直接改產生的文件（`README.md` 的表格、`styles/`、`prompts/`、`docs/`），改 `data/styles.json` 或 `data/fonts.json`；固定文字在 `data/templates/`。

風格總數變動時，所有樣張的頁碼分母都要跟著改並重新產圖，`check.py` 會列出沒改到的。色票像素檢查需要 Pillow（`pip install pillow`）。

## 內容規則
- 只放文字描述與原創提示詞，不上傳別人的圖片或截圖，也不上傳字型檔（`.ttf`、`.otf`、`.woff`、`.woff2` 等）。
- 建議字體只寫名稱、用途、授權與官方來源連結。授權以官方頁為準，查不到就寫「查不到」，不要把某個現有風格說成「官方指定」某套字。
- 正文不放社群貼文連結。若要列靈感來源，只放 GitHub 或官方網站，並去掉追蹤與登入參數（例如 `utm_*`、`fbclid`、`igshid`、`xmt`、token）。
- 不要放個人信箱、電話、帳號密碼、公司內部資訊，或未公開的私人對話。
- 用繁體中文與台灣用語（影片、軟體、程式、帳號）。
- 提交的內容視為以 CC BY 4.0 授權。

## 回報問題
開 Issue，寫明檔案、看到的狀況與日期。
