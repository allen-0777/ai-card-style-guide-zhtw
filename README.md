# AI 圖文卡片風格圖鑑（繁體中文）

一份面向 Threads、Instagram、Facebook 的 AI 圖文卡片風格圖鑑，用繁體中文、台灣用語整理。本專案只整理圖文卡片；動態與短影音另有獨立專案。

> 狀態：第一版（22 種風格）。內容由作者 Allen Chan（wowscly 帳號）整理。示意圖皆為原創內容，正文不放社群貼文連結。

## 風格總覽

目前收錄 **22 種**圖文卡片風格（完整對照見 [prompts/graphic-cards.md](prompts/graphic-cards.md) 文末的風格對照表）。

作者自己的主風格是「藍奶油概念圖風」：奶油底配藍色，一張只講一個觀念、只標一個重點，用白色圓角節點與箭頭畫流程，不放廉價插畫圖示，要有真實截圖或官方 icon。結構接近「概念卡接情境卡風」（先概念卡、再情境卡，附可直接照用的指令）。其他既有風格包括：暗色背景照片風、超大標題加斜體襯線的編輯風、單主色加黑白的統一色調、日系繪本風，以及早期封面測試的簡約白底、深色科技感、手寫筆記風，還有單重點標註風。

後續補入 12 種：博物圖鑑教育資訊風、高階工作流系統卡風、撕紙立體檔案海報風、單線哲思金句風、寬幅引號金句風、書法金句風、暗底金線短句風、淺底玻璃擬態資訊風、米紙手繪分節資訊風、暗金實景日程總覽風、插畫行程總覽風、四格對話漫畫卡風。這 12 種的色碼多為候選方向，由作者決定後再當成正式色票。寬幅引號金句風的示意圖不用真人肖像，預設做成純文字。

## 內容導覽

| 檔案 | 內容 |
|---|---|
| [styles/graphic-cards.md](styles/graphic-cards.md) | 圖文卡片的風格卡片（版面、配色、字體、節奏、適用場景） |
| [prompts/graphic-cards.md](prompts/graphic-cards.md) | 圖文風格的原創生圖提示詞，可直接貼給 Codex |
| [samples-html/](samples-html/) | HTML/CSS 版樣張（JPG，PNG 原檔在 `samples-html/png/`），色碼與文件完全一致，已用程式逐點取樣驗證 |
| [html/](html/) | 上述樣張的 HTML 原始檔（內嵌 CSS，無外部連結），可直接複製修改 |
| [samples/](samples/) | AI 生成版樣張，質感較接近實際成品，但色彩會與文件色碼有些微落差 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 如何貢獻 |
| [LICENSE](LICENSE) | CC BY 4.0（文件授權） |

## 樣張預覽

縮圖為 HTML/CSS 版（色碼與文件一致），點圖看原尺寸；每個風格的 AI 生成版在 [samples/](samples/)。樣張編號與 `styles/graphic-cards.md` 的條目編號不完全相同（例如早期三種封面測試在樣張裡分成 08、09、10），請以風格名稱對照。

<table>
<tr>
<td align="center" width="33%"><a href="samples-html/01-blue-cream.jpg"><img src="thumbs/01-blue-cream.jpg" width="100%" alt="01 藍奶油概念圖風"></a><br><sub>01 藍奶油概念圖風<br><a href="samples/01-blue-cream.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/02-concept-card.jpg"><img src="thumbs/02-concept-card.jpg" width="100%" alt="02 概念卡風"></a><br><sub>02 概念卡風<br><a href="samples/02-concept-card.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/03-situation-card.jpg"><img src="thumbs/03-situation-card.jpg" width="100%" alt="03 情境卡風"></a><br><sub>03 情境卡風<br><a href="samples/03-situation-card.jpg">AI 版</a></sub></td>
</tr>
<tr>
<td align="center" width="33%"><a href="samples-html/04-dark-photo.jpg"><img src="thumbs/04-dark-photo.jpg" width="100%" alt="04 暗底照片風"></a><br><sub>04 暗底照片風<br><a href="samples/04-dark-photo.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/05-big-title-serif.jpg"><img src="thumbs/05-big-title-serif.jpg" width="100%" alt="05 超大標題斜體襯線風"></a><br><sub>05 超大標題斜體襯線風<br><a href="samples/05-big-title-serif.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/06-single-color.jpg"><img src="thumbs/06-single-color.jpg" width="100%" alt="06 單主色統一色調風"></a><br><sub>06 單主色統一色調風<br><a href="samples/06-single-color.jpg">AI 版</a></sub></td>
</tr>
<tr>
<td align="center" width="33%"><a href="samples-html/07-japanese-picture-book.jpg"><img src="thumbs/07-japanese-picture-book.jpg" width="100%" alt="07 日系繪本風"></a><br><sub>07 日系繪本風<br><a href="samples/07-japanese-picture-book.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/08-minimal-white.jpg"><img src="thumbs/08-minimal-white.jpg" width="100%" alt="08 簡約白底風"></a><br><sub>08 簡約白底風<br><a href="samples/08-minimal-white.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/09-dark-tech.jpg"><img src="thumbs/09-dark-tech.jpg" width="100%" alt="09 深色科技感風"></a><br><sub>09 深色科技感風<br><a href="samples/09-dark-tech.jpg">AI 版</a></sub></td>
</tr>
<tr>
<td align="center" width="33%"><a href="samples-html/10-handwritten-note.jpg"><img src="thumbs/10-handwritten-note.jpg" width="100%" alt="10 手寫筆記風"></a><br><sub>10 手寫筆記風<br><a href="samples/10-handwritten-note.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/11-nature-guide.jpg"><img src="thumbs/11-nature-guide.jpg" width="100%" alt="11 博物圖鑑教育資訊風"></a><br><sub>11 博物圖鑑教育資訊風<br><a href="samples/11-nature-guide.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/12-workflow-system-card.jpg"><img src="thumbs/12-workflow-system-card.jpg" width="100%" alt="12 高階工作流系統卡風"></a><br><sub>12 高階工作流系統卡風<br><a href="samples/12-workflow-system-card.jpg">AI 版</a></sub></td>
</tr>
<tr>
<td align="center" width="33%"><a href="samples-html/13-torn-paper-archive.jpg"><img src="thumbs/13-torn-paper-archive.jpg" width="100%" alt="13 撕紙立體檔案海報風"></a><br><sub>13 撕紙立體檔案海報風<br><a href="samples/13-torn-paper-archive.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/14-single-line-quote.jpg"><img src="thumbs/14-single-line-quote.jpg" width="100%" alt="14 單線哲思金句風"></a><br><sub>14 單線哲思金句風<br><a href="samples/14-single-line-quote.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/15-wide-quote-16x9.jpg"><img src="thumbs/15-wide-quote-16x9.jpg" width="100%" alt="15 寬幅引號金句風"></a><br><sub>15 寬幅引號金句風<br><a href="samples/15-wide-quote-16x9.jpg">AI 版</a></sub></td>
</tr>
<tr>
<td align="center" width="33%"><a href="samples-html/16a-calligraphy-rice-paper.jpg"><img src="thumbs/16a-calligraphy-rice-paper.jpg" width="100%" alt="16a 書法金句風（宣紙朱印）"></a><br><sub>16a 書法金句風（宣紙朱印）<br><a href="samples/16a-calligraphy-rice-paper.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/16b-calligraphy-navy-gold.jpg"><img src="thumbs/16b-calligraphy-navy-gold.jpg" width="100%" alt="16b 書法金句風（深藍金箔）"></a><br><sub>16b 書法金句風（深藍金箔）<br><a href="samples/16b-calligraphy-navy-gold.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/17-dark-gold-line.jpg"><img src="thumbs/17-dark-gold-line.jpg" width="100%" alt="17 暗底金線短句風"></a><br><sub>17 暗底金線短句風<br><a href="samples/17-dark-gold-line.jpg">AI 版</a></sub></td>
</tr>
<tr>
<td align="center" width="33%"><a href="samples-html/18-light-glass-info.jpg"><img src="thumbs/18-light-glass-info.jpg" width="100%" alt="18 淺底玻璃擬態資訊風"></a><br><sub>18 淺底玻璃擬態資訊風<br><a href="samples/18-light-glass-info.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/19-kraft-handdrawn-sections.jpg"><img src="thumbs/19-kraft-handdrawn-sections.jpg" width="100%" alt="19 米紙手繪分節資訊風"></a><br><sub>19 米紙手繪分節資訊風<br><a href="samples/19-kraft-handdrawn-sections.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/20-dark-gold-itinerary.jpg"><img src="thumbs/20-dark-gold-itinerary.jpg" width="100%" alt="20 暗金實景日程總覽風"></a><br><sub>20 暗金實景日程總覽風<br><a href="samples/20-dark-gold-itinerary.jpg">AI 版</a></sub></td>
</tr>
<tr>
<td align="center" width="33%"><a href="samples-html/21a-illustrated-itinerary-path.jpg"><img src="thumbs/21a-illustrated-itinerary-path.jpg" width="100%" alt="21a 插畫行程總覽風（路徑）"></a><br><sub>21a 插畫行程總覽風（路徑）<br><a href="samples/21a-illustrated-itinerary-path.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/21b-illustrated-itinerary-ring.jpg"><img src="thumbs/21b-illustrated-itinerary-ring.jpg" width="100%" alt="21b 插畫行程總覽風（環形）"></a><br><sub>21b 插畫行程總覽風（環形）<br><a href="samples/21b-illustrated-itinerary-ring.jpg">AI 版</a></sub></td>
<td align="center" width="33%"><a href="samples-html/22-four-panel-dialogue.jpg"><img src="thumbs/22-four-panel-dialogue.jpg" width="100%" alt="22 四格對話漫畫卡風"></a><br><sub>22 四格對話漫畫卡風<br><a href="samples/22-four-panel-dialogue.jpg">AI 版</a></sub></td>
</tr>
</table>

## 兩種樣張

每個風格都有兩版示意圖：`samples-html/` 是用 HTML/CSS 畫的，色碼與文件逐一吻合，適合照抄色票；`samples/` 是 AI 生成，質感（照片、手寫感、3D 撕紙、毛筆字）比較好，但色彩會有偏差，請以文件和 HTML 版的色碼為準。JPG 壓縮後色碼會差 1 到 3，要抄色碼請以 HTML 或 PNG 為準。HTML 版的毛筆字使用系統字體，沒有該字體的電腦會退回一般襯線體。

## 如何使用

1. 先看上面的風格總覽，決定想靠近哪一種風格。
2. 打開對應的風格卡片，照「特徵」欄的版面、配色、字體做成自己的版本。已確認可保留的色碼可直接當起點；標「由作者決定」的色碼見提示詞中的選項，先選定再產圖。從第 11 種起，示意圖的假文案要直接寫出風格名稱與本張色碼。
3. 用 `prompts/graphic-cards.md` 的提示詞產原創示意圖，並留意檔案裡的檢查清單。
4. 請用自己的內容、配色與角色重做，不要照搬別人的作品、商標、文案與人像。

## 與相近專案的差異

以下是 2026-12-02 前後在 GitHub 找到的相近專案（只列實際開過的）。它們都很有價值，本專案想補的是不同的角度：

| 專案 | 它做什麼 | 與本專案的差異 |
|---|---|---|
| [xhs-prompt-library](https://github.com/gaoren7716-lab/xhs-prompt-library) | 小紅書資訊圖的風格配方庫（簡體） | 本專案面向 Threads、IG、FB，使用繁體中文與台灣用語 |
| [huashu-design](https://github.com/alchaincyf/huashu-design) | 給 AI 代理用的設計風格技能包，含小紅書圖文 | 本專案是給人讀的圖鑑，不需要安裝 |
| [awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2) | 萬用的 GPT 生圖案例庫 | 圖文卡片只是其中一類；本專案專攻社群圖文卡片 |
| [awesome-gemini-visual-gems](https://github.com/AIwork4me/awesome-gemini-visual-gems) | 具名的資訊圖風格整理 | 偏資訊圖；本專案偏社群圖文卡片 |
| [AI-Visual-Prompt-Cookbook](https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook) | 大量藝術風格 JSON，含繁中 README | 偏藝術指導；本專案偏社群卡片類型 |
| [lets-social](https://github.com/letswritetw/lets-social) | 繁中的 IG、FB、Threads 文案與產圖工具 | 它是工具；本專案是可翻閱的風格圖鑑 |

搜尋日期：作者在 2026-12-02 做過搜尋，結論是沒有找到「繁體中文、針對台灣社群平台的圖文卡片風格圖鑑」的同類專案；這只代表當時的搜尋結果，不代表一定不存在。各專案的星數、授權與更新時間會變動，請以各專案頁面為準。

## 限制說明（請先看）

- **示意圖必須原創。** 本專案只放文字描述與可重用的生圖提示詞，不重新散布任何人的圖片。
- **正文不放社群貼文連結。** 靈感來源只列 GitHub 與官方網站，見 `styles/graphic-cards.md` 文末。
- **視覺描述有些是二手的。** 許多風格特徵來自整理過程中的轉述，而不是整理者直接看到原圖。不確定的就寫查不到，不編造。
- 「適用場景」是整理者的建議，不是原作者的說法。
- 色碼與版面數值是作者製作時的設定值，或後續補入風格的候選方向，不是對任何第三方作品的精確量測。藍奶油風的色碼由內容小編整理，尚未逐項透過實作驗證。後續補入風格的色碼由作者決定。
- 風格會隨平台演算法與審美變化，這份圖鑑是 2026 年底的快照。
- 本專案是個人整理，與文中提到的工具與相近專案沒有關係。

## 授權

文件內容以 [CC BY 4.0](LICENSE) 授權：可以分享與改作，請標示出處（Allen Chan）。文中提到的第三方專案與商標，權利屬於原作者。
