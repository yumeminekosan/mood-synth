# 情緒合成器 v0.28 · mio (@yumeminekosan)

待驗收。先在「05 / 我感到不適」設定 sitter 名稱和電話。儲存後，手機下方的「呼叫〔名稱〕」可直接交給電話介面，不需要先打開「我感到不適」。是否實際撥出、接通或有行動訊號由裝置與電信服務決定，網頁無法證實。開面板不撥號、不發訊息；沒有預留電話也能純記錄、播放白噪音、撤回標記。

一鍵呼叫和不適面板都記下當時的拼圖；恢復該顏色可再看到框線。換成同組其他顏色仍提示歷史，但不畫相同顏色的框。「傳訊息」可編輯這次的草稿，複製或從裝置開啟簡訊，支援 Web Share 時也可交給分享選單。依 [Apple 的 URL 規格](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/SMSLinks/SMSLinks.html)，只把收件號碼交給簡訊，不假設能自動填正文。是否發送由使用者在裝置上操作。

sitter 設定僅存目前的瀏覽器，不進日誌匯出，也不包含在發布檔。電話按鈕不需要本頁 API；HTML 可離線開啟，電話本身仍需可用的電信服務。頁面沒有承諾 GitHub Pages 從未載入或斷網重整時仍可開啟。

瀏覽器驗證：5 組虛構情境；攔截了電話和簡訊，沒有實際撥打、發送、驗證接通或測 iPhone 真機。詳見 `mood-v0.28-5-cases.json`。

網頁入口：`index.html`。資料：`mood-drug-db-v027.json`。

用靜態 HTTP 伺服器開啟 `qa.html` 可重跑回歸。
