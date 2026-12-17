# 情緒合成器 v0.32.8 · mio (@yumeminekosan)

[打開情緒合成器](https://yumeminekosan.github.io/mood-synth/?v=0.32.8)

**512 張融合牌。** 保留原有 128 張，加上 384 張原創象徵牌。融合頁可按牌名、編號或牌組查找；翻閱時可看縮圖和牌意，不改動正在融合的牌。八個拍位只改圖像與敘事，不是藥量或風險指標。

**記錄和牌意分開。** 可從日記把已記錄用藥事件關聯到一張融合牌。實際已記錄量只讀顯示；參考製劑的反應與原始警示另列，不以拍位判斷過量風險。日記和牌面關聯只存瀏覽器；目前日誌匯出不含拍位書籤。請從同一瀏覽器開啟新版，舊日記仍用 v0.32.5 的儲存方式。

**版式。** 依 [冰島 FÍT《Art Can Heal》](https://www.lhi.is/en/birna-og-arnar-unnu-til-tveggja-verdlauna-a-fit-verdlaunahatidinni/) 把表現性集中到封面，保留短而清楚的資料層；參考 [冰島設計獎 Hjaltalín ∞](https://www.honnunarmidstod.is/en/ha-frettir/icelandic-design-award-2021-celebrated-in-groska)，讓縮圖主圖對應牌組意象，不再以編號隨機配圖。英國 D&AD、美國 AIGA、瑞典 Svensk Bokkonst 的十二個公開案例用於小樣本構圖擬合；未複製案例圖像、未讀取個人資料，也未以冰島案例重新訓練模型。

**回退版式。** [v0.32.5 版式](https://yumeminekosan.github.io/mood-synth/rollback-v0.32.5.html) 可繼續讀取同一份正式版日記，不會顯示 v0.32.8 的牌面書籤；更早的 [v0.32.2 版式回退](https://yumeminekosan.github.io/mood-synth/rollback-compatible.html) 一併保留。

## v0.32.5 及之前

[打開情緒合成器](https://yumeminekosan.github.io/mood-synth/?v=0.32.5)

**v0.32.5 北歐版式：** 手機首頁把「此刻自評」和「HiTOP 色譜」並列；可以直接把三軸色片用作拼圖底色。融合牌、藥物資料、曲線日記和求助入口保留。HiTOP 色譜是自評映射，不是診斷量表；融合牌不是用藥預測。

**更新前若開著舊分頁：** 先保存並關閉舊分頁，再從主入口進入。首次成功保存時沿用同瀏覽器的舊日記；之後舊版分頁的新記錄不會自動進新版。實際日記只留在使用者瀏覽器，未上傳。

**回退版式：** [v0.32.2 版式回退](https://yumeminekosan.github.io/mood-synth/rollback-compatible.html) 使用與新版相同的日記儲存，可看新版寫入的記錄。歷史版本不是日記回退入口。

## 歷史版本

**v0.30 融合塔羅：** 選原始感受和藥卡後，用色深翻牌。八種牌意包含「牌意／下一幕／反思問題」；相同自評產生相同解讀，藥卡只參與配色與組合署名。臨床證據、嚴重警示和求助仍獨立。

**v0.29 卡面更新：** 玩家主題卡按情緒圖鑑與自評張力改變稀有度；特殊組合有閃卡。怪物卡的收藏星依目錄商品名數量，缺資料不評級，不代表臨床少見。可追溯的嚴重標籤警示用「六星危險 Boss」獨立顯示，不增加收藏星級。配色深度、真藥或劑量不能提高玩家星級。

待驗收。先在「05 / 我感到不適」設定 sitter 名稱和電話。儲存後，手機下方的「呼叫〔名稱〕」可直接交給電話介面，不需要先打開「我感到不適」。是否實際撥出、接通或有行動訊號由裝置與電信服務決定，網頁無法證實。開面板不撥號、不發訊息；沒有預留電話也能純記錄、播放白噪音、撤回標記。

一鍵呼叫和不適面板都記下當時的拼圖；恢復該顏色可再看到框線。換成同組其他顏色仍提示歷史，但不畫相同顏色的框。「傳訊息」可編輯這次的草稿，複製或從裝置開啟簡訊，支援 Web Share 時也可交給分享選單。依 [Apple 的 URL 規格](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/SMSLinks/SMSLinks.html)，只把收件號碼交給簡訊，不假設能自動填正文。是否發送由使用者在裝置上操作。

sitter 設定僅存目前的瀏覽器，不進日誌匯出，也不包含在發布檔。電話按鈕不需要本頁 API；HTML 可離線開啟，電話本身仍需可用的電信服務。頁面沒有承諾 GitHub Pages 從未載入或斷網重整時仍可開啟。

瀏覽器驗證：5 組虛構情境；攔截了電話和簡訊，沒有實際撥打、發送、驗證接通或測 iPhone 真機。詳見 `mood-v0.30-5-cases.json`。

網頁入口：`index.html`。資料：`mood-drug-db-v027.json`。

用靜態 HTTP 伺服器開啟 `qa.html` 可重跑回歸。
